"""Pack Disk A resources. Sector indices and Z80 destinations come from layout.asm."""
import re
from .assembly import assemble, asm_text, constants, engine, resource_table, script
from .codec import decode_block,encode_block
from .kanji import read_visual_txt

def pack(b):
 out=bytearray();raw=bytearray()
 def flush():
  if raw:out.append(len(raw));out.extend(raw);raw.clear()
 i=0
 while i<len(b):
  j=b.rfind(b[i:i+3],max(0,i-255),i+2) if i+3<=len(b) else -1
  if j<0:
   raw.append(b[i]);i+=1
   if len(raw)==127:flush()
  else:
   n=3
   while n<130 and i+n<len(b) and b[j+n]==b[i+n]:n+=1
   flush();out.extend((128+n-3,i-j));i+=n
 flush();out.append(0);return bytes(out)

def convert(data, root):
    cfg = constants(asm_text(root, 'layout.asm'))
    image = bytearray(data)
    sector = cfg['SectorSize']
    tracks = cfg['TrackSectors']

    def offset(i):
        return cfg['DiskData'] + i * cfg['SectorStride']

    def read(i, n=1):
        return bytearray().join(
            decode_block(image[offset(k):offset(k)+sector], cfg['Correction']-k//tracks)
            for k in range(i, i+n)
        )

    def write(i, block):
        if len(block) % sector:
            raise ValueError('sector size')
        for pos in range(0, len(block), sector):
            k = i + pos // sector
            image[offset(k):offset(k)+sector] = encode_block(
                block[pos:pos+sector], cfg['Correction']-k//tracks)

    table = read(cfg['TableSector'])

    def resource(number):
        pos = number * cfg['RecordSize']
        track, first, count = table[pos:pos+3]
        return (track-cfg['FirstTrack'])*tracks + first-1, count

    # Keep each compressed stream within its original read window.
    archive = bytearray()
    offsets = []
    for i in range(cfg['MusicCount']):
        start, count = resource(cfg['MusicFirst']+i)
        packed = pack(read(start, count))
        if len(packed) > count*sector:
            raise ValueError('resource overflow')
        if len(archive) % sector + len(packed) > count*sector:
            archive.extend(bytes(-len(archive) % sector))
        offsets.append(len(archive))
        archive.extend(packed)
    capacity = cfg['MusicSectors'] * sector
    if len(archive) > capacity:
        raise ValueError('archive overflow')
    write(cfg['MusicSector'], archive.ljust(capacity, b'\0'))
    sub = read(cfg['SubSector'], cfg['SubCount'])
    engine(root, 'sub', sub, cfg['SubBase'])
    engine(root, 'table', table, cfg['TableBase'])
    resource_table(root, table, offsets)
    write(cfg['SubSector'], sub)
    write(cfg['TableSector'], table)

    files = sorted((root/'source/kanji').glob('glyph*.txt'))
    glyphs = {chr(int(f.name.split('+')[1][:4], 16)): read_visual_txt(f) for f in files}
    slots = {c:i for i,c in enumerate(glyphs)}
    # Resident error glyphs must load before a failed drive request.
    messages = re.findall(r'^\s*MESSAGE "([^"]*)"', asm_text(root,'scripts/error07.asm'), re.M)
    chars = list(dict.fromkeys(c for c in ''.join(messages) if c in glyphs))
    error_font = b''.join(glyphs[c] for c in chars)
    if len(error_font) > sector:
        raise ValueError('ERROR 07 font exceeds one sector')
    error = read(cfg['ErrorSector'])
    engine(root, 'error07', error, cfg['ErrorBase'], error_glyphs=chars)
    write(cfg['ErrorSector'], error)
    write(cfg['ErrorFontSector'], error_font.ljust(sector, b'\0'))

    pool = pack(b''.join(glyphs.values()))
    if len(pool) > cfg['PackedLimit']:
        raise ValueError('font overflow')
    blob = bytearray(cfg['FontSectors'] * sector)
    blob[:len(pool)] = pool

    def index(pos, chars, macro, limit):
        # WLA-DX resolves each slot into a little-endian pointer.
        rows = ''.join(f'{macro} {slots[c]}\n' for c in chars)
        src = asm_text(root, 'layout.asm') + rows + 'IndexEnd\nIndexSize:\n'
        linked, labels = assemble(root, src)
        end = pos + labels['IndexSize']
        if end > limit:
            raise ValueError('font index overflow')
        blob[pos:end] = linked[:end-pos]
        return end

    main = read(cfg['MainSector'], cfg['MainCount'])
    engine(root, 'event', main, cfg['MainBase'])
    write(cfg['MainSector'], main)
    pos = cfg['IndexOffset']
    for i in range(cfg['SceneCount']):
        start, count = resource(cfg['FirstEvent']+i)
        event = read(start, count)
        stream, chars = script(root, f'event{i+1}', glyphs, len(event))
        event[:len(stream)] = stream
        end = pos + cfg['IndexStride']
        index(pos, chars, 'EventPointer', min(end, len(blob)))
        pos = end
        write(start, event)

    for key in ('Ending', 'Gameover'):
        name = key.lower()
        start = cfg[key+'Sector']
        overlay = read(start, cfg[key+'Count'])
        address = cfg[key+'Start']
        stream, chars = script(root, name, glyphs, cfg[key+'Limit']-address)
        dest = address - cfg['MainBase']
        if not 0 <= dest <= dest+len(stream) <= len(overlay):
            raise ValueError(name+' stream outside overlay')
        overlay[dest:dest+len(stream)] = stream
        engine(root, name, overlay, cfg['MainBase'], index=pos)
        if key == 'Gameover':
            if len(chars)*cfg['GlyphBytes'] > cfg['BootstrapBase']-cfg['OverlayCache']:
                raise ValueError('gameover glyphs overlap bootstrap')
            engine(root, 'bootstrap', blob, cfg['OverlayLoad'], index=pos)
        pos = index(pos, chars, 'OverlayPointer', len(blob))
        write(start, overlay)
    write(cfg['FontSector'], blob)
    return image
