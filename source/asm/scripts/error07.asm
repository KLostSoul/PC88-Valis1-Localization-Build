; ErrorNo, DiskNo, DriveNo의 숫자는 실행 중 갱신한다.
.org $be8a ; end $bedd
ErrorText:
    .db $41
    .dw $23d0
    MESSAGE "ERROR 0"
ErrorNo:
    MESSAGE "1"
    .dw $23d0
    .db $02,$41
    MESSAGE "게임디스크 "
DiskNo:
    MESSAGE "1를"
    .db $02,$31
    MESSAGE "드라이브 "
DriveNo:
    MESSAGE "2에 넣고"
    .db $02,$21
    MESSAGE "리턴 키를 눌러 주세요。"
    .db $02
