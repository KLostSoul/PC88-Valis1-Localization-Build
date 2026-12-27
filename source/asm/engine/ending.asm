; MAIN ending overlay | absolute addresses, exclusive end

.org $0103 ; end $0106
    call LoadFont

.org $0165 ; end $024f
    exx
    ld hl,$4ae0
    exx
    ld hl,$00a0
    ld ($1b1e),hl
    ld a,$28
    ld ($1adf),a
    call L017f
    ld hl,$ff60
    ld ($1b1e),hl
    ret
L017f:
    ld iyl,$0a
L0182:
    ld a,$48
    out ($32),a
    call L0c28
    call L0b51
    ld a,$08
    out ($32),a
    call $051b
    ld d,$19
    call $057c
    call $051b
    ld d,$19
    call $057c
    call $051b
    ld d,$19
    call $057c
    call $051b
    ld d,$19
    call $057c
    call $051b
    ld d,$19
    call $057c
    call $051b
    ld d,$19
    call $057c
    call $051b
    ld d,$19
    call $057c
    call $051b
    ld d,$19
    call $057c
    call $051b
    ld d,$19
    call $057c
    call $051b
    ld d,$19
    call $057c
    call $051b
    ld d,$19
    call $057c
    call $051b
    ld d,$19
    call $057c
    dec iyl
    jr nz,L0182
    ld a,$48
    out ($32),a
    xor a
    out ($35),a
    call L0c28
    call L0b51
    ret
    xor a
    out ($35),a
    ld a,$08
    out ($32),a
    ld b,$0f
    call $024f
    call L0b45
    ld b,$28
    call $024f
    call L0c28
    call L0b45
    ld b,$32
    call $024f
    call L0c28
    call L0b45
    ld b,$3c
L0229:
    call $026a
    call $025d
    call $026a
    ld a,($1e18)
    or a
    jr z,L0229
    ld b,$10
    call $024f
    call $050a
    ld a,$08
    out ($32),a
FinalScreen:
    call $025d
    ld d,$05
    call $057c
    jp FinalScreen

.org $039c ; end $04f2
    ld a,$72
    call $0acc
    call $0add
    ld hl,$c4b0
    call $09b7
    ld d,$00
    call $057c
    ld hl,$c4d8
    call L0b04
    ld a,$73
    call $0acc
    call $09d0
    ld d,$05
    call $057c
    call $0a4e
    ld hl,$c4d8
    call $09be
    ld d,$00
    call $057c
    ld hl,$c4b0
    call L0b04
    ld a,$74
    call $0acc
    call $0a4e
    ld d,$05
    call $057c
    call $09d0
    ld hl,$c4b0
    call $09b7
    ld d,$00
    call $057c
    ld hl,$c4d8
    call L0b04
    ld a,$75
    call $0acc
    call $09d0
    ld d,$05
    call $057c
    call $0a4e
    ld hl,$c4d8
    call $09b7
    ld d,$00
    call $057c
    ld hl,$c4b0
    call L0b04
    ld a,$77
    call $0acc
    call $0a4e
    ld d,$05
    call $057c
    call $09d0
    ld hl,$c4b0
    call $09b7
    ld d,$00
    call $057c
    ld hl,$c988
    call L0b04
    ld a,$69
    call $0acc
    call $09d0
    ld d,$05
    call $057c
    call $0a4e
    ld hl,$c4d8
    call $09b7
    ld d,$00
    call $057c
    ld hl,$c4b0
    call L0b04
    ld a,$7a
    call $0acc
    call $0a4e
    ld d,$05
    call $057c
    call $09d0
    ld a,$06
    out ($59),a
    ld a,$02
    out ($58),a
    ld hl,$c4b0
    call $09b7
    ld d,$00
    call $057c
    ld hl,$ce38
    call L0b04
    ld a,$7b
    call $0acc
    call $09d0
    ld d,$05
    call $057c
    call $0a4e
    ld a,$04
    out ($58),a
    inc a
    out ($59),a
    ld hl,$c4d8
    call $09b7
    ld d,$00
    call $057c
    ld hl,$c4b0
    call L0b04
    ld a,$7d
    call $0acc
    call $0a4e
    ld d,$05
    call $057c
    call $09d0
    ld hl,$c4b0
    call $09b7
    ld d,$00
    call $057c
    ld hl,$ce38
    call L0b04
    ld a,$7e
    call $0acc
    call $09d0
    ld d,$05
    call $057c
    call $0a4e
    ld hl,$c4d8
    ld a,$07
    out ($58),a
    call $09b7
    ld d,$00
    call $057c
    ld hl,$c960
    call L0b04
    ret

.org $0b04 ; end $0b62
L0b04:
    ld ($0c68),hl
    call L0c49
    jp ReadText
    ld hl,($0b64)
    ld ($0c68),hl
    call L0c49
ReadText:
    ld hl,($0b62)
    ld e,(hl)
    ld a,e
    cp END_TOKEN
    jr z,L0b5d
    inc hl
    ld d,(hl)
    inc hl
    ld ($0b62),hl
    ld hl,($0c66)
    ld a,$48
    out ($32),a
    call DrawGlyph
    xor a
    out ($35),a
    ld a,$08
    out ($32),a
    jp ReadText
    ld hl,($0b66)
    ld ($0c68),hl
    call L0c49
    jp ReadText
L0b45:
    ld hl,($0b68)
    ld ($0c68),hl
    call L0c49
    jp ReadText
L0b51:
    ld hl,$f084
    ld ($0c68),hl
    call L0c49
    jp ReadText
L0b5d:
    inc hl
    ld ($0b62),hl
    ret

.org $0b6a ; end $0c61
DrawGlyph:
    push hl
    ld a,d
    or a
    jr z,L0bba
    ld hl,($0c66)
    ld ($0bb8),sp
    ld sp,$0050
    call L0bbc
    add hl,sp
    call L0bbc
    add hl,sp
    call L0bbc
    call L0bbc
    add hl,sp
    call L0bbc
    add hl,sp
    call L0bbc
    call L0bbc
    add hl,sp
    call L0bbc
    add hl,sp
    call L0bbc
    add hl,sp
    call L0bbc
    call L0bbc
    add hl,sp
    call L0bbc
    add hl,sp
    call L0bbc
    call L0bbc
    add hl,sp
    call L0bbc
    add hl,sp
    call L0bbc
    call L0be1
    ld sp,$0000
L0bba:
    pop hl
    ret
L0bbc:
    out ($eb),a
    jp ReadFont
L0bc1:
    ld a,d
    out ($e9),a
    out ($ea),a
    nop
    nop
    in a,($e8)
    ld c,a
    in a,($e9)
    ld b,a
    out ($eb),a
L0bd0:
    inc de
    ld a,$07
    out ($34),a
    ld a,$80
    out ($35),a
    ld (hl),b
    inc hl
    ld (hl),c
    dec hl
    xor a
    out ($35),a
    ret
L0be1:
    push hl
    ld a,($0c62)
    ld d,a
    ld a,($0c64)
    inc a
    cp d
    jp nc,L0bfb
    ld ($0c64),a
    ld hl,($0c66)
    inc hl
    inc hl
    ld ($0c66),hl
    pop hl
    ret
L0bfb:
    xor a
    ld ($0c64),a
    ld a,($0c63)
    ld d,a
    ld a,($0c65)
    inc a
    cp d
    jr c,L0c16
    xor a
    ld ($0c65),a
    ld hl,($0c68)
    ld ($0c66),hl
    pop hl
    ret
L0c16:
    ld ($0c65),a
    ld hl,($0c68)
    ld de,$04b0
    ld b,a
L0c20:
    add hl,de
    djnz L0c20
    ld ($0c66),hl
    pop hl
    ret
L0c28:
    ld a,$48
    out ($32),a
    xor a
    out ($34),a
    ld hl,$ebd0
    ld de,$ebd1
    ld bc,$12c0
    ld a,$80
    out ($35),a
    ld (hl),$ff
    ldir
    xor a
    ld ($0035),a
    ld a,$08
    out ($32),a
    ret
L0c49:
    push hl
    ld a,$48
    out ($32),a
    ld a,$08
    out ($32),a
    xor a
    ld ($0c64),a
    ld ($0c65),a
    ld hl,($0c68)
    ld ($0c66),hl
    pop hl
    ret

.org $1c1e ; end $1c87
LoadFont:
    call $0558
    ld a,OverlayResource
    call $0acc
    ld hl,OverlayLoad
    ld de,OverlayPool
    call L1c47
    ld hl,OverlayLoad+FontOffset
    ld de,OverlayCache
L1c35:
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
    jr L1c35
L1c47:
    ld a,(hl)
    inc hl
    or a
    ret z
    jp m,L1c55
    ld c,a
    ld b,$00
    ldir
    jr L1c47
L1c55:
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
    jr L1c47
ReadFont:
    ld a,d
    cp >HangulBase
    jr c,L1c81
    push hl
    ld h,d
    ld l,e
    add hl,hl
    ld bc,OverlayCache
    add hl,bc
    ld b,(hl)
    inc hl
    ld c,(hl)
    pop hl
    jp L0bd0
L1c81:
    ld a,e
    out ($e8),a
    jp L0bc1

.org $1ca3 ; end $1ca6
    ld sp,$28f0

.org $0b62 ; end $0b6a
    .dw EndingStart,$c4d8,$c4b0,$f536
