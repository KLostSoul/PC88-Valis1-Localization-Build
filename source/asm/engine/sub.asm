; SUB disk transfer and music decompression | absolute addresses, exclusive end

.org $783b ; end $783e
    call L7ed7

.org $7ed7 ; end $7efe
L7ed7:
    ld hl,MusicBuffer
    ld a,($7f58)
    or a
    ret nz
    ld a,($7f5f)
    sub MusicFirst
    ret c
    cp MusicCount
    ret nc
    push de
    add a,a
    add a,<MusicPointers
    ld l,a
    ld h,>MusicPointers
    ld e,(hl)
    inc hl
    ld d,(hl)
    ex de,hl
    ld de,MusicDest
    call $7248
    pop de
    ld hl,MusicDest
    ret
