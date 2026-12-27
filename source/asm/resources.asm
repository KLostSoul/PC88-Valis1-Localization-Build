; Resource 00 loads the extra error glyph sector.
.org TableBase+2
PatchError:
.db 2
EndError:

; PackedOffset is measured from MusicSector. Preserve the original read count and destination.
.macro PackedMusic
.org TableBase+(MusicFirst+\1)*RecordSize
PatchMusic\@:
.db FirstTrack+((MusicSector+(\2 / SectorSize)) / TrackSectors)
.db 1+((MusicSector+(\2 / SectorSize)) # TrackSectors)
EndMusic\@:
.org MusicPointers+2*\1
PatchPtr\@:
.dw MusicBuffer+(\2 # SectorSize)
EndPtr\@:
.endm

PackedMusic 0, PackedOffset0
PackedMusic 1, PackedOffset1
PackedMusic 2, PackedOffset2
PackedMusic 3, PackedOffset3
PackedMusic 4, PackedOffset4
PackedMusic 5, PackedOffset5
PackedMusic 6, PackedOffset6
PackedMusic 7, PackedOffset7
PackedMusic 8, PackedOffset8
PackedMusic 9, PackedOffset9
PackedMusic 10, PackedOffset10
PackedMusic 11, PackedOffset11
PackedMusic 12, PackedOffset12
PackedMusic 13, PackedOffset13
PackedMusic 14, PackedOffset14

.macro FontRecord
.org TableBase+\1*RecordSize
PatchFont\@:
.db FirstTrack+(FontSector / TrackSectors), 1+(FontSector # TrackSectors)
.db FontSectors,0
.dw \2,0
EndFont\@:
.endm
FontRecord EventResource, EventLoad
FontRecord OverlayResource, OverlayLoad
