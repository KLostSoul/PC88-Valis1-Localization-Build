; MAIN defeat and scrolling credits | absolute addresses, exclusive end

.org $0103 ; end $0106
    call L17f4

.org $0152 ; end $0154
    ld a,$30

.org $041e ; end $046a
ReadFixed:
    ld hl,($046a)
    ld e,(hl)
    ld a,e
    cp END_TOKEN
    jr z,L0465
    inc hl
    ld d,(hl)
    inc hl
    ld ($046a),hl
    ld hl,($05df)
    ld a,$48
    out ($32),a
    call L0472
    xor a
    out ($35),a
    ld a,$08
    out ($32),a
    jp ReadFixed
    ld hl,($046e)
    ld ($05dd),hl
    ld ($05df),hl
    ld ($05e1),hl
    call L05c3
    jp ReadFixed
    ld hl,($0470)
    ld ($05dd),hl
    ld ($05df),hl
    ld ($05e1),hl
    call L05c3
    jp ReadFixed
L0465:
    inc hl
    ld ($046a),hl
    ret

.org $0472 ; end $05db
L0472:
    push hl
    ld a,d
    cp $12
    call z,L04c6
    ld hl,($05df)
    ld ($04c2),sp
    ld sp,$0050
    call L04d1
    add hl,sp
    call L04d1
    add hl,sp
    call L04d1
    call L04d1
    add hl,sp
    call L04d1
    add hl,sp
    call L04d1
    call L04d1
    add hl,sp
    call L04d1
    add hl,sp
    call L04d1
    add hl,sp
    call L04d1
    call L04d1
    add hl,sp
    call L04d1
    add hl,sp
    call L04d1
    call L04d1
    add hl,sp
    call L04d1
    add hl,sp
    call L04d1
    call L04f4
    ld sp,$0000
L04c4:
    pop hl
    ret
L04c6:
    ld a,e
    cp $10
    ret nz
    call L04f4
    pop hl
    jp L04c4
L04d1:
    jp L17c7
L04d4:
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
L04e3:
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
L04f4:
    push hl
    ld a,($05db)
    inc a
    cp $14
    jp nc,L050b
    ld ($05db),a
    ld hl,($05df)
    inc hl
    inc hl
    ld ($05df),hl
    pop hl
    ret
L050b:
    xor a
    ld ($05db),a
    ld a,($05dc)
    inc a
    cp $0b
    jr c,L0523
    xor a
    ld ($05dc),a
    ld hl,($05dd)
    ld ($05df),hl
    pop hl
    ret
L0523:
    ld ($05dc),a
    ld hl,($05e1)
    ld de,$04b0
    add hl,de
    ld ($05e1),hl
    ld ($05df),hl
    pop hl
    ret
    ld hl,$ebc0
    ld de,$ebc1
    ld bc,$12c0
    xor a
    out ($34),a
    ld a,$80
    out ($35),a
    ld (hl),$ff
    ldir
    xor a
    ld ($0035),a
    ret
RowOrigin:
    .dw $c4ec
    ld hl,(RowOrigin)
    ld de,(RowOrigin)
    inc de
    xor a
    out ($34),a
    ld a,$80
    out ($35),a
    ld ixh,$b9
L0562:
    ld (hl),$ff
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ldi
    ld bc,$0028
    add hl,bc
    ex de,hl
    add hl,bc
    ex de,hl
    dec ixh
    jr nz,L0562
    xor a
    out ($35),a
    ret
L05c3:
    push hl
    ld a,$48
    out ($32),a
    ld a,$08
    out ($32),a
    xor a
    ld ($05db),a
    ld ($05dc),a
    ld hl,($05e1)
    ld ($05df),hl
    pop hl
    ret

.org $1717 ; end $17ff
ScrollLine:
    ld b,$14
    ld hl,$2900
    ld ($1713),hl
L171f:
    push bc
    call ScrollChar
    pop bc
    djnz L171f
    ret
    ld hl,$2900
    ld de,$2901
    ld bc,$0640
    ld (hl),$00
    ldir
    ret
ScrollChar:
    ld hl,($046a)
    ld e,(hl)
    ld a,e
    cp END_TOKEN
    jr nz,L1740
    inc hl
    ld e,(hl)
L1740:
    inc hl
    ld d,(hl)
    inc hl
    ld ($046a),hl
    call L1752
    ld hl,($1713)
    inc hl
    inc hl
    ld ($1713),hl
    ret
L1752:
    push hl
    ld a,d
    cp $12
    call z,L17a3
    ld hl,($1713)
    ld ($179f),sp
    ld sp,$0050
    call L17ab
    add hl,sp
    call L17ab
    add hl,sp
    call L17ab
    call L17ab
    add hl,sp
    call L17ab
    add hl,sp
    call L17ab
    call L17ab
    add hl,sp
    call L17ab
    add hl,sp
    call L17ab
    add hl,sp
    call L17ab
    call L17ab
    add hl,sp
    call L17ab
    add hl,sp
    call L17ab
    call L17ab
    add hl,sp
    call L17ab
    add hl,sp
    call L17ab
    ld sp,$0000
L17a1:
    pop hl
    ret
L17a3:
    ld a,e
    cp $10
    ret nz
    pop hl
    jp L17a1
L17ab:
    jp L17d7
L17ae:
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
L17bd:
    inc de
    ld a,b
    or (hl)
    ld (hl),a
    inc hl
    ld a,c
    or (hl)
    ld (hl),a
    dec hl
    ret
L17c7:
    bit 7,d
    jr z,L17d1
    call ReadFont
    jp L04e3
L17d1:
    ld a,e
    out ($e8),a
    jp L04d4
L17d7:
    bit 7,d
    jr z,L17e1
    call ReadFont
    jp L17bd
L17e1:
    ld a,e
    out ($e8),a
    jp L17ae
ReadFont:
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
    ret
L17f4:
    call $02c1
    ; Keep the defeat music at $7000 intact.
    ld a,OverlayResource
    call $02a9
    jp BootstrapBase

; Preserve the unused decoder tail following the live bootstrap.
.org $17ff ; end $1816
    .db $7f ; operand of overwritten AND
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
    .db $18,$da ; inactive displacement from overwritten loader

.org $046a ; end $0472
    .dw GameoverStart,$ebd6,$c4c6,$d786

.org $15f6 ; end $170e
Scroll:
    ld a,$48
    out ($32),a
    ld a,$90
    out ($35),a
    call $1727
    ld bc,($170f)
ScrollStep:
    push bc
    call ShiftRows
    call CopyRow
    push hl
    ld hl,$07d0
Delay:
    dec hl
    ld a,h
    or l
    jr nz,Delay
    pop hl
    pop bc
    dec bc
    ld a,b
    or c
    jp nz,ScrollStep
    ret
ShiftRows:
    ld de,$c9c4
    ld hl,$ca14
    ld a,$90
    out ($35),a
    ld a,($170e)
    ld ixh,a
Shift:
    .repeat 40
    ldi
    .endr
    ld bc,40
    add hl,bc
    ex de,hl
    add hl,bc
    ex de,hl
    dec ixh
    jp nz,Shift
    ret
CopyRow:
    ld a,$48
    out ($32),a
    ld a,$80
    out ($35),a
    ld a,7
    out ($34),a
    ld de,($1715)
    ld hl,($1711)
    .repeat 40
    ldi
    .endr
    ld bc,40
    add hl,bc
    ld ($1711),hl
    ld a,0
    inc a
    ld ($16f5),a
    cp 16
    ret c
    xor a
    ld ($16f5),a
    ld hl,$2900
    ld ($1711),hl
    call $1727
    call ScrollLine
    ret
