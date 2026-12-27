; MAIN event engine and glyph cache | absolute addresses, exclusive end

.org $015f ; end $019c
    ld a,FirstEvent+0
    jp $01b5
    ld a,$16
    call $0231
    ld a,FirstEvent+1
    jp $01b5
    ld a,$17
    call $0231
    ld a,FirstEvent+2
    jp $01b5
    ld a,FirstEvent+3
    jp $01b5
    ld a,$1e
    call $0231
    ld a,FirstEvent+4
    jp $01b5
    ld a,FirstEvent+5
    call LoadFont
    ld a,$48
    out ($32),a
    call $0273
    call $01ce
    ld hl,EventStart
    call NextCommand

.org $01b5 ; end $01ce
    call LoadFont
    ld a,$48
    out ($32),a
    xor a
    out ($35),a
    call $0273
    call $01ce
    ld hl,EventStart
    call NextCommand
    jp $0143

.org $028f ; end $02ab
    di
    push af
    ld a,$00
    inc a
    ld ($0292),a
    call $13c7
    ld a,$07
    out ($e4),a
    in a,($09)
    ld ($02cd),a
    in a,($01)
    ld ($02cc),a
    pop af
    ei
    ret

.org $02e4 ; end $0659
NextCommand:
    ld a,($02cc)
    bit 7,a
    ret z
    xor a
    out ($35),a
Dispatch:
    ld e,(hl)
    inc hl
    ld a,e
    ld ($0c84),a
    and CommandMask
    jp z,Character
    cp OP_POSE & CommandMask
    jp z,Animated
    cp OP_MOTION & CommandMask
    jp z,L0342
    cp OP_EFFECT & CommandMask
    jp z,L04f3
    cp OP_PALETTE & CommandMask
    jp z,L0577
    cp OP_CLEAR & CommandMask
    jp z,L0610
    cp OP_MODE6 & CommandMask
    jp z,L0609
    cp OP_MODE7 & CommandMask
    jp z,L0602
    cp SilentFlag
    jp z,Character
    cp OP_LOAD & CommandMask
    jp z,L0546
    cp OP_BACKDROP & CommandMask
    jp z,L0596
    cp OP_MUSIC & CommandMask
    jp z,L065b
    cp $0c
    jp z,L04f1
    cp $0d
    jp z,L04f2
    cp $0e
    ld a,($0c84)
    cp END_TOKEN
    ret z
    ret
L0342:
    ld a,e
    and $f0
    ld e,a
    ld d,(hl)
    inc hl
L0348:
    ld a,(hl)
    srl a
    srl a
    srl a
    srl a
    jp z,L04a3
    ex af,af'
    ld a,($02cd)
    ld b,a
    bit 6,b
    jp z,L03b0
    ex af,af'
    push hl
    exx
    ld bc,$2830
    call L069b
    ld hl,($2820)
    ld a,($2823)
    ld ixh,a
    ld a,($2822)
    call L06aa
    exx
    pop hl
    ld a,($2824)
    call WaitTicks
L037d:
    ld a,(hl)
    and CommandMask
    jp z,L04a3
    ex af,af'
    ld a,($02cd)
    ld b,a
    bit 6,b
    jp z,L03ac
    ex af,af'
    push hl
    exx
    ld bc,$2830
    call L069b
    ld hl,($2820)
    ld a,($2823)
    ld ixh,a
    ld a,($2822)
    call L06aa
    exx
    pop hl
    ld a,($2824)
    call WaitTicks
L03ac:
    inc hl
    jp L0348
L03b0:
    ex af,af'
    jp L037d
    ex af,af'
    jp L03ac
; Bit 3 selects silent text. D >= $17 takes the speaking path.
Character:
    ld a,e
    and $f0
    ld e,a
    ld d,(hl)
    inc hl
    ld a,($0c84)
    and SilentFlag
    jp nz,Silent
    ld a,d
    cp >DigitZero
    jr c,Punctuation
    ld a,$02
    call Face
    ld a,($2804)
    call WaitTicks
    ld a,$03
    call Face
    ld a,$48
    out ($32),a
    call DrawGlyph
    ld a,$08
    out ($32),a
    push hl
    ld hl,$0659
    call Beep
    pop hl
    ld a,$02
    call Face
    ld a,($2804)
    call WaitTicks
    ld a,$01
    call Face
    ld a,$05
    call WaitTicks
    jp NextCommand
; Patch the immediate operand at $041B with E for the wait table.
Punctuation:
    cp >U0020
    ld a,e
    ld ($041b),a
    ld a,$48
    out ($32),a
    jp c,L041a
    call DrawGlyph
    ld a,$08
    out ($32),a
L041a:
    ld a,$00
    ld d,$32
    cp <U3002
    jr z,L0438
    ld d,$1e
    cp <U3001
    jr z,L0438
    cp <U30FB
    jr z,L0438
    ld d,$20
    cp <UFF1F
    jr z,L0438
    cp <UFF01
    jr z,L0438
    ld d,$10
L0438:
    ld a,d
    call WaitTicks
    jp NextCommand
Silent:
    ld a,$48
    out ($32),a
    call DrawGlyph
    ld a,$08
    out ($32),a
    ld a,$0a
    call WaitTicks
    jp NextCommand
; Consume packed pose nibbles after the character.
Animated:
    ld a,e
    and $f0
    ld e,a
    ld d,(hl)
    ld a,d
    inc hl
    cp $12
    jp c,L0478
    push af
    ld a,$48
    out ($32),a
    call DrawGlyph
    ld a,$08
    out ($32),a
    pop af
    cp >DigitZero
    jp c,L0478
    push hl
    ld hl,$0659
    call Beep
    pop hl
L0478:
    ld a,$04
    call WaitTicks
    ld a,(hl)
    srl a
    srl a
    srl a
    srl a
    jp z,L04a3
    call Face
    ld a,$04
    call WaitTicks
    ld a,(hl)
    and CommandMask
    jp z,L04a3
    call Face
    ld a,($2804)
    call WaitTicks
    inc hl
    jr L0478
L04a3:
    ld a,$48
    out ($32),a
    xor a
    out ($35),a
    inc hl
    jp NextCommand
; A = threshold. ESC pauses, SPACE forces zero. IRQ increments $0292.
WaitTicks:
    push de
    ld d,a
    ld a,($02cd)
    bit 7,a
    jr z,Pause
    bit 6,a
    jr nz,L04bd
    ld d,$00
L04bd:
    ld a,($0292)
    cp d
    jr c,L04bd
    xor a
    ld ($0292),a
    pop de
    ret
Pause:
    ld a,($02cd)
    bit 7,a
    jr z,Pause
L04d0:
    ld a,($02cd)
    bit 7,a
    jr nz,L04d0
L04d7:
    ld a,($02cd)
    bit 7,a
    jr z,L04d7
    pop de
    ret
    push hl
    push bc
    ld b,a
L04e3:
    ld hl,$1000
L04e6:
    dec hl
    ld a,l
    or h
    jp nz,L04e6
    djnz L04e3
    pop bc
    pop hl
    ret
L04f1:
    ret
L04f2:
    ret
L04f3:
    exx
    ld hl,$2900
    exx
    inc hl
    ld a,(hl)
    inc hl
    ld b,(hl)
    cp $01
    jp z,L0512
    cp $02
    jp z,L0523
    cp $03
    jp z,L0534
    cp $04
    cp $05
    jp L04a3
L0512:
    ld a,$28
    ld ($07f6),a
    push hl
L0518:
    push bc
    call $084d
    pop bc
    djnz L0518
    pop hl
    jp L04a3
L0523:
    ld a,$28
    ld ($07f6),a
    push hl
L0529:
    push bc
    call $08e8
    pop bc
    djnz L0529
    pop hl
    jp L04a3
L0534:
    ld a,$78
    ld ($07a5),a
    push hl
L053a:
    push bc
    call $0992
    pop bc
    djnz L053a
    pop hl
    jp L04a3
    ret
L0546:
    ld a,$48
    out ($32),a
    xor a
    out ($35),a
    inc hl
    push hl
    ld a,(hl)
    push af
    call $0231
    pop af
    cp $70
    jr c,L0571
    sub $70
    dec a
    ld h,$00
    ld l,a
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    ld de,$9000
    add hl,de
    ld de,$2800
    ld bc,$0040
    ldir
L0571:
    pop hl
    jp L04a3
L0575:
    jr L0575
L0577:
    inc hl
    ld d,(hl)
L0579:
    inc hl
    ld a,(hl)
    cp PALETTE_END
    jp z,L04a3
    srl a
    srl a
    srl a
    srl a
    add a,$54
    ld c,a
    ld a,(hl)
    and $0f
    out (c),a
    ld a,d
    call WaitTicks
    jr L0579
L0596:
    xor a
    out ($35),a
    ld a,$08
    out ($32),a
    inc hl
    ld a,(hl)
    cp $01
    jp z,L05b6
    cp $02
    jp z,L05c1
    cp $03
    jp z,L05cc
    cp $04
    jp z,L05db
    jp L04a3
L05b6:
    push hl
    call L05e6
    call L06aa
    pop hl
    jp L04a3
L05c1:
    push hl
    call L05e6
    call $06d7
    pop hl
    jp L04a3
L05cc:
    push hl
    call L05e6
    ld de,$2530
    add hl,de
    call $073a
    pop hl
    jp L04a3
L05db:
    push hl
    call L05f4
    call $0777
    pop hl
    jp L04a3
L05e6:
    ld hl,$c4c4
    ld ixh,$78
    ld a,$28
    exx
    ld hl,$2900
    exx
    ret
L05f4:
    ld hl,$c4c4
    ld ixh,$28
    ld a,$78
    exx
    ld hl,$2900
    exx
    ret
L0602:
    ld a,$33
    out ($31),a
    jp L04a3
L0609:
    ld a,$3b
    out ($31),a
    jp L04a3
L0610:
    call L0c69
    jp L04a3
; Port $40, half-period from $2805. SPACE suppresses the tone.
Beep:
    ld a,($2805)
    ld b,a
    ld a,($02cd)
    bit 6,a
    ret z
    di
    ld a,(hl)
    ld d,a
    inc hl
    cp $ff
    jr z,L0649
L0628:
    ld c,b
    ld a,$a1
    out ($40),a
L062d:
    dec de
    ld a,d
    and a
    jr z,L0644
    dec c
    jr nz,L062d
    ld c,b
    ld a,$01
    out ($40),a
L063a:
    dec de
    ld a,d
    and a
    jr z,L0644
    dec c
    jr nz,L063a
    jr L0628
L0644:
    inc a
    out ($40),a
    ei
    ret
L0649:
    ei
    ld a,d
    call L064f
    ret
L064f:
    ex af,af'
    xor a
L0651:
    dec a
    jr nz,L0651
    ex af,af'
    dec a
    jr nz,L064f
    ret

.org $0659 ; end $065b
    .db $10,$00 ; beep duration byte

.org $065b ; end $06d7
L065b:
    inc hl
    ld a,(hl)
    or a
    jp m,L0667
    ld ($1442),a
    jp L0672
L0667:
    di
    push hl
    call $0d6d
    xor a
    ld ($0d9c),a
    pop hl
    ei
L0672:
    jp L04a3
Face:
    ex af,af'
    ld a,($02cd)
    ld b,a
    bit 6,b
    jp z,L0699
    ex af,af'
    push hl
    exx
    ld bc,$2810
    call L069b
    ld hl,($2800)
    ld a,($2803)
    ld ixh,a
    ld a,($2802)
    call L06aa
    exx
    pop hl
    ret
L0699:
    ex af,af'
    ret
L069b:
    dec a
    add a,a
    ld h,$00
    ld l,a
    add hl,bc
    ld a,(hl)
    inc hl
    ld d,(hl)
    ld e,a
    push de
    exx
    pop hl
    exx
    ret
L06aa:
    ld ($07f6),a
    ld a,$08
    out ($32),a
L06b1:
    out ($5c),a
    push hl
    call $07f5
    pop hl
    out ($5d),a
    push hl
    call $07f5
    pop hl
    out ($5e),a
    push hl
    call $07f5
    pop hl
    ld de,$0050
    add hl,de
    dec ixh
    jp nz,L06b1
    ld a,$48
    out ($32),a
    xor a
    out ($35),a
    ret

.org $0b8f ; end $0c84
DrawGlyph:
    push hl
    ld a,d
    or a
    jr z,L0bdf
    ld hl,($0c89)
    ld ($0bdd),sp
    ld sp,$0050
    call DrawRow
    add hl,sp
    call DrawRow
    add hl,sp
    call DrawRow
    call DrawRow
    add hl,sp
    call DrawRow
    add hl,sp
    call DrawRow
    call DrawRow
    add hl,sp
    call DrawRow
    add hl,sp
    call DrawRow
    add hl,sp
    call DrawRow
    call DrawRow
    add hl,sp
    call DrawRow
    add hl,sp
    call DrawRow
    call DrawRow
    add hl,sp
    call DrawRow
    add hl,sp
    call DrawRow
    call L0c06
    ld sp,$0000
L0bdf:
    pop hl
    ret
DrawRow:
    jp ReadFont
L0be4:
    out ($e8),a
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
L0bf5:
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
L0c06:
    push hl
    ld a,($0c85)
    ld d,a
    ld a,($0c87)
    inc a
    cp d
    jp nc,L0c20
    ld ($0c87),a
    ld hl,($0c89)
    inc hl
    inc hl
    ld ($0c89),hl
    pop hl
    ret
L0c20:
    xor a
    ld ($0c87),a
    ld a,($0c86)
    ld d,a
    ld a,($0c88)
    inc a
    cp d
    jr c,L0c3e
    call L0c50
    xor a
    ld ($0c88),a
    ld hl,($0c8b)
    ld ($0c89),hl
    pop hl
    ret
L0c3e:
    ld ($0c88),a
    ld hl,($0c8b)
    ld de,$04b0
    ld b,a
L0c48:
    add hl,de
    djnz L0c48
    ld ($0c89),hl
    pop hl
    ret
L0c50:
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
    ret
L0c69:
    push hl
    ld a,$48
    out ($32),a
    call L0c50
    ld a,$08
    out ($32),a
    xor a
    ld ($0c87),a
    ld ($0c88),a
    ld hl,($0c8b)
    ld ($0c89),hl
    pop hl
    ret

.org $15b8 ; end $15d6
; RAM glyphs start at $C100. Other tokens use KANJI ports.
ReadFont:
    ld a,d
    cp >HangulBase
    jr c,L15d0
    cp >HangulLimit
    jr nc,L15d0
    push hl
    ld h,d
    ld l,e
    add hl,hl
    ld bc,EventCache
    add hl,bc
    ld b,(hl)
    inc hl
    ld c,(hl)
    pop hl
    jp L0bf5
L15d0:
    out ($eb),a
    ld a,e
    jp L0be4

.org $1790 ; end $17ca
; Load EventResource before the scene. IndexStride separates the six pointer lists.
LoadFont:
    push af
    ld a,EventResource
    call $0231
    ld hl,EventLoad
    ld de,EventPool
    call Unpack
    pop af
    push af
    sub FirstEvent
    ld hl,EventLoad+IndexOffset
    ld bc,IndexStride
    or a
    jr z,L17b0
L17ac:
    add hl,bc
    dec a
    jr nz,L17ac
L17b0:
    ld de,EventCache
L17b3:
    ld c,(hl)
    inc hl
    ld b,(hl)
    inc hl
    ld a,b
    or c
    jr z,L17c6
    push hl
    ld h,b
    ld l,c
    ld bc,$0020
    ldir
    pop hl
    jr L17b3
L17c6:
    pop af
    jp $0231

.org $17d0 ; end $17f6
Unpack:
    ld a,(hl)
    inc hl
    or a
    ret z
    jp m,L17de
    ld c,a
    ld b,$00
    ldir
    jr Unpack
L17de:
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
    jr Unpack
