; SUB resource table decompressor | absolute addresses, exclusive end

.org $7248 ; end $726e
L7248:
    ld a,(hl)
    inc hl
    or a
    ret z
    jp m,L7256
    ld c,a
    ld b,$00
    ldir
    jr L7248
L7256:
    and $7f
    add a,$03
    ld c,a
    ld b,$00
    ld a,(hl)
    inc hl
    push hl
    push de
    ld l,a
    ld h,$00
    ex de,hl
    or a
    sbc hl,de
    pop de
    ldir
    pop hl
    jr L7248
