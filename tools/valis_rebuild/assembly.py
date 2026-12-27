"""Translate UTF-8 script operands and link Z80 patches with WLA-DX."""
from pathlib import Path
import tempfile,subprocess,re
HEADER=""".memorymap
 defaultslot 0
 slotsize $10000
 slot 0 $0000
.endme
.rombanksize $10000
.rombanks 1
.bank 0 slot 0
"""
def assemble(root,source):
    tools=root.resolve()/'tools/wla_dx_v10.8'
    with tempfile.TemporaryDirectory() as folder:
        tmp=Path(folder)
        (tmp/'main.asm').write_text(HEADER+source+'\n',encoding='utf8')
        (tmp/'link').write_text('[objects]\nmain.o\n')
        for exe,args in [('wla-z80','-o main.o main.asm'),('wlalink','-S link main.bin')]:
            result=subprocess.run([tools/(exe+'.exe'),*args.split()],cwd=tmp,capture_output=True,text=True,errors='replace')
            if result.returncode:
                raise ValueError(result.stderr+result.stdout)
        labels={name:int(addr,16) for addr,name in re.findall(r'^00:([a-fA-F0-9]+) (\w+)',(tmp/'main.sym').read_text(),re.M)}
        return (tmp/'main.bin').read_bytes(),labels

def asm_text(root, name):
    return (root / 'source/asm' / name).read_text(encoding='utf8').rstrip() + '\n'


def constants(source):
    # The packer also needs the assembler's physical layout and validation limits.
    return {key: int(value.replace('$', '0x'), 0)
            for key, value in re.findall(r'(?m)^\.define\s+(\w+)\s+(\$[\da-fA-F]+|\d+)\s*$', source)}


def resource_table(root, table, offsets):
    layout = asm_text(root, 'layout.asm')
    cfg = constants(layout)
    if len(offsets) != cfg['MusicCount']:
        raise ValueError('music resource count')
    packed = ''.join(f'.define PackedOffset{i} {pos}\n' for i, pos in enumerate(offsets))
    data, labels = assemble(root, layout + packed + asm_text(root, 'resources.asm'))
    # Only linked records replace original bytes. Leave intervening entries intact.
    base = cfg['TableBase']
    patches = {key[5:]: value for key,value in labels.items() if key.startswith('Patch')}
    if not patches:
        raise ValueError('resource table has no records')
    for suffix, start in patches.items():
        label = 'Patch' + suffix
        end = labels['End' + suffix]
        if not base <= start < end <= base + len(table):
            raise ValueError('resource outside table: ' + label)
        table[start-base:end-base] = data[start:end]


def tokens(cfg, chars, error=False):
    codes = {chr(int(k[1:], 16)): k for k in cfg if re.fullmatch(r'U[0-9A-F]{4}', k)}
    for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz':
        base = 'UpperBase' if c.isupper() else 'LowerBase'
        codes[c] = f'({base}+TokenStep*{ord(c.lower())-ord("a")})'
    base = 'ErrorHangul' if error else 'HangulBase'
    codes.update({c: f'({base}+TokenStep*{i})' for i,c in enumerate(chars)})
    if error:
        codes.update({str(i): f'(DigitZero+TokenStep*{i})' for i in range(10)})
    return codes

def engine(root,name,target,base,index=0,error_glyphs=None):
    src=(root/'source/asm/engine'/f'{name}.asm').read_text(encoding='utf8')
    if name=='error07':
        codes=tokens(constants(asm_text(root,'commands.asm')),error_glyphs,True)
        def message(m):
            lines=[]
            for c in m[1]:
                if c==' ':
                    lines.append('.db ErrorSpace')
                elif c in codes:
                    lines.append('.dw '+codes[c])
                else:
                    raise ValueError(f'error07.asm missing glyph {c}')
            return '\n'.join(lines)
        src+=re.sub(r'MESSAGE "([^"]*)"',message,(root/'source/asm/scripts/error07.asm').read_text(encoding='utf8'))
    spans=[]
    def mark(m):
        i=len(spans)
        spans.append(tuple(int(x,16) for x in m.groups()))
        return (f'Limit{i-1}:\n' if i else '')+m[0]
    src=re.sub(r'\.org \$(\w+) ; end \$(\w+)',mark,src)
    src+=f'\nLimit{len(spans)-1}:\n'
    data,labels=assemble(root,asm_text(root,'layout.asm')+asm_text(root,'commands.asm')+f'.define FontOffset {index}\n'+src)
    for i,(a,z) in enumerate(spans):
        stop=labels[f'Limit{i}']
        if name=='error07' and a==labels['ErrorText'] and a<=stop<=z:
            target[a-base:z-base]=data[a:stop].ljust(z-a,b'\0')
            continue
        if stop!=z or not base<=a<z<=base+len(target):
            raise ValueError(f'{name} ${a:04X}: expected end ${z:04X}, got {labels[f"Limit{i}"]:04X}')
        target[a-base:z-base]=data[a:z]

def script(root,name,glyphs,capacity):
    path=root/'source/asm/scripts'/f'{name}.asm'
    definitions=asm_text(root,'commands.asm')
    cfg=constants(definitions)
    event=name.startswith('event')
    lines=path.read_text(encoding='utf8').splitlines()
    chars=list(dict.fromkeys(c for line in lines for s in re.findall('"([^"]*)"',line.split(';')[0]) for c in s if c in glyphs))
    if event:
        chars.sort()
        limit=constants(asm_text(root,'layout.asm'))['SceneGlyphs']
        if len(chars)>limit:
            raise ValueError(f'{name}: {len(chars)} / {limit} glyphs')
    codes=tokens(cfg,chars)
    source=[]
    # Cumulative line counts at the six scroll delimiters.
    scroll_ends = [v for k,v in cfg.items() if k.startswith('ScrollEnd')]
    fixed = cfg['FixedPages']
    page_count = fixed + len(scroll_ends)
    pages=scroll=width=0
    for num,line in enumerate(lines,1):
        line=line.split(';')[0].strip()
        if not line:continue
        if re.fullmatch(r'\w+:',line):
            source.append(line)
            continue
        op,_,args=line.partition(' ')
        error=f'{path.name}:{num} {line}'
        if op in ('END_PAGE','END_EVENT'):
            if event!=(op=='END_EVENT') or args:raise ValueError(error)
            if name == 'gameover':
                if pages < fixed:
                    if not width: raise ValueError(error+' empty fixed page')
                elif pages >= page_count or scroll != scroll_ends[pages-fixed]:
                    raise ValueError(error+' misplaced scroll boundary')
            pages+=1
            width=0
            source.append('EmitEnd')
        elif event and op=='REST':
            if args: raise ValueError(error)
            source.append('EmitRest')
        elif event and 'OP_'+op in cfg:
            values=params(args,error)
            if op in ('POSE','MOTION'):
                check_motion(values[1:],error,cfg['CommandMask'])
            elif op=='PALETTE':
                if len(values)<2 or values[-1]!=cfg['PALETTE_END'] or cfg['PALETTE_END'] in values[1:-1]:
                    raise ValueError(error)
            elif len(values)!=cfg['ARGS_'+op]:
                raise ValueError(error)
            source.append(f'EmitCommand OP_{op}, {args}')
        else:
            m=re.fullmatch(r'"([^"]*)"(?: (.+))?',args.strip())
            if not m or op not in (('TEXT','SPEECH','PUNCT','ANIM') if event else ('CREDIT','TEXT','SCROLL')):
                raise ValueError(error)
            text,tail=m.groups()
            if name == 'gameover' and (op == 'SCROLL') != (pages >= fixed):
                raise ValueError(error+f' expected {fixed} fixed pages before scrolling')
            if op=='SCROLL':
                scroll+=1
                if len(text)!=cfg['ScrollCells']:raise ValueError(error+' wrong scroll width')
            elif not event:
                width+=len(text)
                if width>cfg['PageCells']:raise ValueError(error+' page overflow')
            for c in text:
                if c not in codes:raise ValueError(error+' missing glyph '+c)
                if op=='PUNCT' and cfg.get(codes[c],cfg['DigitZero'])>=cfg['DigitZero']:
                    raise ValueError(error)
            if op=='ANIM':
                if len(text)!=1 or not tail:raise ValueError(error)
                check_motion(params(tail,error),error,cfg['CommandMask'])
                source.append(f'EmitAnimated {codes[text]}, {tail}')
            elif tail:
                raise ValueError(error)
            else:
                directive='EmitSilent' if event and op=='TEXT' else '.dw'
                source.extend(f'{directive} {codes[c]}' for c in text)
    expected_pages = 1 if event else cfg['EndingPages'] if name=='ending' else page_count
    expected_scroll = scroll_ends[-1] if name=='gameover' else 0
    if pages != expected_pages or scroll != expected_scroll or not source or source[-1]!='EmitEnd':
        raise ValueError(name+' invalid page count or terminator')
    data,labels=assemble(root,definitions+'\n'.join(source)+'\nScriptEnd:')
    size=labels['ScriptEnd']
    if size>capacity:raise ValueError(f'{name}: {size} / {capacity} bytes')
    return data[:size],chars

def params(args,error):
    if not re.fullmatch(r'\$[\da-fA-F]{2}(?:,\s*\$[\da-fA-F]{2})*',args):
        raise ValueError(error)
    return bytes.fromhex(args.replace('$','').replace(',',' '))


def check_motion(values,error,mask):
    # A zero nibble ends the sequence, including the high nibble.
    if not values or values[-1]&mask and values[-1]>>4:
        raise ValueError(error)
    if any(not (v&mask and v>>4) for v in values[:-1]):
        raise ValueError(error)
