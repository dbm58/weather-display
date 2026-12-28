import displayio

import colors

RAINDROP_7x10 = [
    "...#...",
    "...#...",
    "..###..",
    "..###..",
    ".#####.",
    "#######",
    "#######",
    "#######",
    ".#####.",
    "..###..",
]

class Icons:
    def __init__(self):
        self._raindrop_bmp = self._make_bitmap(RAINDROP_7x10)

    def _make_bitmap(self, template):
        h = len(template)
        w = len(template[0])
        bmp = displayio.Bitmap(w, h, 2)
        for r, row in enumerate(template):
            for c, ch in enumerate(row):
                if ch == "#":
                    bmp[c, r] = 1
        return bmp

    def _make_tilegrid(self, bitmap, color):
        palette = displayio.Palette(2)
        palette[0] = 0x000000
        palette[1] = color
        palette.make_transparent(0)
        return displayio.TileGrid(bitmap, pixel_shader=palette)

    @property
    def raindrop(self):
        """Returns a fresh TileGrid each time it is accessed."""
        return self._make_tilegrid(self._raindrop_bmp, colors.LTBLUE)

icons = Icons()
