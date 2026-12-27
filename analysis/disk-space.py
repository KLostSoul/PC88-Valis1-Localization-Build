# Historical capacity trial using the pre-RAM Disk A image. Run from the project root with a private scratch directory.
import sys, struct, csv, collections, itertools, hashlib
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
from tools.valis_rebuild.kanji import read_visual_txt
from tools.valis_rebuild.codec import decode_block, encode_block

def pack(b):
    out = bytearray()
    raw = bytearray()

    def flush():
        if raw:
            out.append(len(raw))
            out.extend(raw)
            raw.clear()
    i = 0
    while i < len(b):
        j = b.rfind(b[i:i + 3], max(0, i - 255), i + 2) if i + 3 <= len(b) else -1
        if j < 0:
            raw.append(b[i])
            i += 1
            if len(raw) == 127:
                flush()
        else:
            n = 3
            while n < 130 and i + n < len(b) and (b[j + n] == b[i + n]):
                n += 1
            flush()
            out.extend((128 + n - 3, i - j))
            i += n
    flush()
    out.append(0)
    return bytes(out)
if len(sys.argv) != 4:
    raise SystemExit("usage: disk-space.py LOG_DIR LEGACY_DISK_A ORIGINAL_DISK_B")
root = Path(sys.argv[1])
assert len(list(root.glob('reads?.log'))) == 6
glyphs = b''.join((read_visual_txt(f) for f in sorted(Path('source/kanji').glob('glyph*.txt'))))
assert len(glyphs) == 15232
print('glyphs', hashlib.sha256(glyphs).hexdigest())
for idx, f in enumerate(map(Path, sys.argv[2:])):
    drive = 'AB'[idx]
    d = f.read_bytes()
    seen = collections.Counter((int(l.split()[2], 16) for g in root.glob('reads?.log') for l in g.read_text().splitlines() if int(l.split()[1]) == idx))
    starts = sorted(set((i for i in struct.unpack_from('<164I', d, 32) if i)))
    L = []
    for start in starts:
        a = start
        for j in range(int.from_bytes(d[start + 4:start + 6], 'little')):
            n = int.from_bytes(d[a + 14:a + 16], 'little')
            b = d[a + 16:a + 16 + n]
            L.append((a + 16, b))
            a += 16 + n
    assert len(L) == 422 and set(seen) <= dict(L).keys()
    D = [decode_block(b, 0) for a, b in L[32:]]
    T = D[0]
    M = bytes(((x - T[6]) % 256 for x in T))
    R = {}
    U = collections.defaultdict(list)
    for i in range(128):
        t, r, n, c, l, h, a, b = M[8 * i:8 * i + 8]
        if 2 <= t <= 79 and 1 <= r <= 5 and (0 < n <= 390) and ((t - 2) * 5 + r - 1 + n <= 390):
            j = (t - 2) * 5 + r - 1
            R[i] = (j, n, c, l + h * 256, a, b)
            for k in range(j, j + n):
                U[k].append(i)
    print(drive, len(seen), sum(seen.values()), len(U), len(R))
    best = sorted([((1024 - len(pack(x)) - 4) // 32, i) for i, x in enumerate(D) if i >= 11 and U[i] and (L[i + 32][0] in seen) and (not (idx == 0 and 93 <= i <= 107))], reverse=True)
    plan = {}
    cursor = 0
    for slots, i in best:
        if cursor == 476:
            break
        count = min(slots, 476 - cursor)
        assert count > 0
        plan[i] = (cursor, count)
        cursor += count
    assert cursor == 476
    back = bytearray(len(glyphs))
    free = 0
    with (root / (drive + '.bin')).open('wb') as test, Path('analysis/tables/disk-' + drive + '.csv').open('w', newline='') as out:
        w = csv.writer(out, lineterminator='\n')
        w.writerow('offset,c,h,r,n,size,reads,resource_ids,flat,tail_run,packed,first_glyph,count,slack'.split(','))
        for k, (a, b) in enumerate(L):
            i = k - 32
            decoded = D[i] if i >= 0 else b
            tail = len(list(next(itertools.groupby(decoded[::-1]))[1]))
            z = pack(decoded)
            first = count = slack = 0
            if i in plan:
                start, count = plan[i]
                first = start + 1
                slack = 1024 - 4 - len(z) - count * 32
                assert slack >= 0
                free += slack
                buf = struct.pack('<HH', start, count) + z + bytes(slack) + glyphs[start * 32:(start + count) * 32]
                buf = decode_block(encode_block(buf, 0), 0)
                start, count = struct.unpack_from('<HH', buf)
                back[start * 32:(start + count) * 32] = buf[-count * 32:]
                assert encode_block(decoded, 0) == b
                test.write(buf + decoded)
            w.writerow([f'{a:05X}', *d[a - 16:a - 12], len(b), seen[a], ' '.join((f'{x:02X}' for x in U.get(i, []))), int(len(set(b)) == 1), tail, len(z), first, count, slack])
    assert back == glyphs and len(plan) == [27, 31][idx]
    print('sectors', len(plan), 'slack', free, 'glyph roundtrip', back == glyphs)
