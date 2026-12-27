; Disk A logical sector 0 starts at DiskData, after the two short-sector tracks.
; Start addresses are inclusive. Limit addresses are exclusive.
.define DiskData $24c0
.define SectorStride $410
.define SectorSize $400
.define FirstTrack 2
.define TrackSectors 5
.define Correction 62
.define TableSector 0
.define TableBase $7000
.define RecordSize 8
.define SubSector 1
.define SubCount 2
.define SubBase $7700
.define ErrorSector 3
.define ErrorBase $bb63
.define ErrorFontSector 4
.define MainSector 5
.define MainCount 6
.define MainBase $0100
.define EndingSector 11
.define EndingCount 9
.define EndingStart $0c6a
.define EndingLimit $1a90
.define GameoverSector 20
.define GameoverCount 8
.define GameoverStart $05e4
.define GameoverLimit $12f1

.define MusicFirst $10
.define MusicCount 15
.define MusicSector 51
.define MusicSectors 11
.define MusicPointers $7210
.define MusicBuffer $4000
.define MusicDest $5800

.define EventStart $9680
.define FirstEvent $51
.define SceneCount 6
.define EventResource $57
.define OverlayResource $58
.define FontSector 62
.define FontSectors 12
.define EventLoad $6000
.define OverlayLoad $9000
.define EventPool $2000
.define OverlayPool $2900
.define EventCache $c100
.define OverlayCache $a000
.define BootstrapBase $af00
.define PackedLimit $1f00
.define IndexOffset $2000
.define IndexStride 600
.define GlyphBytes 32
.define SceneGlyphs 263

.macro EventPointer
.dw EventPool+GlyphBytes*\1
.endm
.macro OverlayPointer
.dw OverlayPool+GlyphBytes*\1
.endm
.macro IndexEnd
.dw 0
.endm
