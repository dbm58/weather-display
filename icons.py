import displayio

import colors


RAINDROP_12x16 = [
    ".....##.....",
    ".....##.....",
    "....####....",
    "....####....",
    "...######...",
    "...######...",
    "..########..",
    "..########..",
    ".##########.",
    ".##########.",
    "############",
    "############",
    "############",
    ".##########.",
    "..########..",
    "....####....",
]

def _make_bitmap(template):
    height = len(template)
    width = len(template[0])
    bitmap = displayio.Bitmap(width, height, 2)
    for row_idx, row in enumerate(template):
        for col_idx, ch in enumerate(row):
            if ch == "#":
                bitmap[col_idx, row_idx] = 1
    return bitmap

# Build the pixel bitmap once at import time so every TileGrid shares it in RAM
_RAINDROP_BITMAP = _make_bitmap(RAINDROP_12x16)

def raindrop(color=colors.LTBLUE, x=0, y=0):
    palette = displayio.Palette(2)
    palette[0] = 0x000000
    palette[1] = color
    palette.make_transparent(0)
    return displayio.TileGrid(
        _RAINDROP_BITMAP,
        pixel_shader=palette,
        x=x,
        y=y,
        width=1,
        height=1,
    )
