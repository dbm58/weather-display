import time
import board
import displayio
import terminalio

from adafruit_display_shapes.rect import Rect
from adafruit_display_text.bitmap_label import Label as BitmapLabel

import colors
from paged_view import PagedView


display = board.DISPLAY
root = displayio.Group()

# Example: 80px left sidebar, PagedView fills the remaining right area
SIDEBAR_W = 80
MAIN_W = display.width - SIDEBAR_W
root.append(Rect(0,0,SIDEBAR_W,display.height, fill=colors.GREEN))

# Build pages sized to MAIN_W
pages = []
for i in range(4):
    lbl = BitmapLabel(
        terminalio.FONT,
        text=f"Page {i + 1}",
        scale=2,
        anchor_point=(0.5, 0.5),
        anchored_position=(MAIN_W // 2, 70),
    )
    pages.append(lbl)

# Header passed as [None, 'Dashboard'] -> only center text is set
paged_view = PagedView(
    x=SIDEBAR_W,
    y=0,
    width=MAIN_W,
    height=display.height,
    header=[None, "Dashboard"],
    pages=pages,
)
root.append(paged_view)
display.root_group = root

# Consumer-owned timer loop
last_switch = time.monotonic()
while True:
    if time.monotonic() - last_switch >= 5.0:
        paged_view.next_page()
        last_switch = time.monotonic()

