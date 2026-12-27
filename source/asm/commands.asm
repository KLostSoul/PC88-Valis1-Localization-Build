; Event stream. EmitCommand receives the opcode followed by its operands.
.define OP_POSE $11
.define OP_MOTION $12
.define OP_EFFECT $13
.define OP_PALETTE $14
.define OP_CLEAR $15
.define OP_MODE6 $16
.define OP_MODE7 $17
.define OP_LOAD $19
.define OP_BACKDROP $1a
.define OP_MUSIC $1b
.define ARGS_CLEAR 1
.define ARGS_MODE6 1
.define ARGS_MODE7 1
.define ARGS_LOAD 2
.define ARGS_BACKDROP 2
.define ARGS_MUSIC 2
.define ARGS_EFFECT 3
.define CommandMask $0f
.define HangulLimit $9100
.define PALETTE_END $80
.define REST_TOKEN $1110
.define END_TOKEN $0f
.define SilentFlag $08
.define MotionFlag $01
.define TokenStep $10
.define HangulBase $8000
.define ErrorHangul $7800
.define ErrorSpace $11
.define DigitZero $1700
.define UpperBase $2610
.define LowerBase $3610
; UTF-8 symbol names are Unicode code points.
.define U0020 $1210
.define U3001 $1220
.define U3002 $1230
.define U30FB $1260
.define UFF1F $1290
.define UFF01 $12a0
.define U201C $2280
.define U201D $2290
.define U25A0 $1430
.define U2026 $2270

.macro EmitCommand
.repeat NARGS
.db \1
.shift
.endr
.endm

.macro EmitRest
.dw REST_TOKEN
.endm
.macro EmitEnd
.db END_TOKEN
.endm
.macro EmitSilent
.dw \1 | SilentFlag
.endm
.macro EmitAnimated
.dw \1 | MotionFlag
.shift
.repeat NARGS
.db \1
.shift
.endr
.endm

; Script layout validation
.define EndingPages 24
.define FixedPages 15
.define PageCells 200
.define ScrollCells 20
.define ScrollEnd1 10
.define ScrollEnd2 17
.define ScrollEnd3 22
.define ScrollEnd4 31
.define ScrollEnd5 33
.define ScrollEnd6 35
