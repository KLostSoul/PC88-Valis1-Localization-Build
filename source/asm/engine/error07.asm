; ERROR 07 | boot overlay
.org $bd06 ; end $bd08
    .dw ErrorNo
.org $bd11 ; end $bd13
    .dw DriveNo
.org $bd17 ; end $bd19
    .dw DiskNo
.org $bd20 ; end $bd22
    .dw DiskNo

.org $bd28 ; end $bd2b
    ld hl,ErrorRow

.org $bd56 ; end $bd88
    ld hl,$e2c5
    ld de,ErrorText
    call $be2f
    ld hl,$d1e6
    call $be2f
    ld hl,$d786
    call $be2f
    ld hl,$dd26
    call $be2f
Lbd71:
    in a,($01)
    rla
    jr c,Lbd71
Lbd76:
    in a,($01)
    rla
    jr nc,Lbd76
    ld a,$08
    out ($32),a
    call $bd92
    xor a
    out ($35),a
    out ($5f),a
    ret

.org $be2f ; end $be73
    ld a,($be87)
    out ($34),a
Lbe34:
    ld a,(de)
    inc de
    bit 1,a
    ret nz
    bit 0,a
    jr z,Lbe48
    and $f0
    rrca
    rrca
    rrca
    ld c,a
    ld b,$00
    add hl,bc
    jr Lbe34
Lbe48:
    push hl
    ld c,a
    ld a,(de)
    ld b,a
    inc de
    push de
    ld de,$0050
    rst 38h
    add hl,de
    rst 38h
    add hl,de
    rst 38h
    rst 38h
    add hl,de
    rst 38h
    add hl,de
    rst 38h
    rst 38h
    add hl,de
    rst 38h
    add hl,de
    rst 38h
    add hl,de
    rst 38h
    rst 38h
    add hl,de
    rst 38h
    add hl,de
    rst 38h
    rst 38h
    add hl,de
    rst 38h
    add hl,de
    rst 38h
    pop de
    pop hl
    inc hl
    inc hl
    jp Lbe34

; RST 38h. $7800..$79FF map to $F000..$F3FF after doubling.
; Select main RAM with port $32=$18, then restore ALU VRAM with $48.
; RightByte is in the writable BD00 copy, outside the display window.
.org $bedd ; end $bf00
ErrorRow:
    ld a,b
    cp >ErrorHangul
    jp c,$be73
    push hl
    ld h,b
    ld l,c
    add hl,hl
    ld a,$18
    out ($32),a
    ld a,(hl)
    inc hl
    ld h,(hl)
    ld l,a
    ld a,$48
    out ($32),a
    ld a,h
    ld (RightByte+1),a
    ld a,l
    pop hl
    ld (hl),a
    inc hl
RightByte:
    ld (hl),$00
    dec hl
    inc bc
    ret
