; MAIN game-over font bootstrap | absolute addresses, exclusive end

.org $af00 ; end $af47
    ld hl,OverlayLoad
    ld de,OverlayPool
    call Laf21
    ld hl,OverlayLoad+FontOffset
    ld de,OverlayCache
Laf0f:
    ld c,(hl)
    inc hl
    ld b,(hl)
    inc hl
    ld a,b
    or c
    ret z
    push hl
    ld h,b
    ld l,c
    ld bc,$0020
    ldir
    pop hl
    jr Laf0f
Laf21:
    ld a,(hl)
    inc hl
    or a
    ret z
    jp m,Laf2f
    ld c,a
    ld b,$00
    ldir
    jr Laf21
Laf2f:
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
    jr Laf21
