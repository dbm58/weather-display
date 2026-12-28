import time
import board
import displayio
import os
import terminalio

from adafruit_display_shapes.rect import Rect
from adafruit_display_text.bitmap_label import Label as BitmapLabel
from adafruit_pyportal import PyPortal

import colors
from paged_view import PagedView
from view_daily import Daily


MONTHS = ("", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")

def format_header_time(t=None):
    t = t or time.localtime()
    return f"{MONTHS[t.tm_mon]} {t.tm_mday}, {t.tm_hour:02d}:{t.tm_min:02d}"

pyportal = PyPortal()
display = board.DISPLAY
root = displayio.Group()

paged_view = PagedView(
    x=0,
    y=0,
    width=display.width,
    height=display.height,
    header=['Weekly Outlook', None, '11:12']
)
root.append(paged_view)
display.root_group = root

# Build pages
paged_view.add_page(Daily(display.width, paged_view.content_height))
for i in range(2):
    lbl = BitmapLabel(
        terminalio.FONT,
        text=f"Page {i + 1}",
        scale=2,
        anchor_point=(0.5, 0.5),
        anchored_position=(display.width // 2, 70),
    )
    paged_view.add_page(lbl)

last_sync = 0
last_time_str = ""
last_switch = time.monotonic()
while True:
    now = time.monotonic()

    # Sync RTC with Adafruit IO at startup and once per hour
    if last_sync == 0 or (now - last_sync) >= 3600:
        try:
            pyportal.get_local_time(os.getenv("TIMEZONE"))
            last_sync = now
        except (ValueError, RuntimeError, ConnectionError, OSError) as err:
            print("Time sync failed:", err)

    # Refresh header text only when the minute rolls over
    current_str = format_header_time()
    if current_str != last_time_str:
        paged_view.header.right_text = current_str
        last_time_str = current_str

    if now - last_switch >= 5.0:
        paged_view.next_page()
        last_switch = now

    #  50ms sleep keeps from pegging the CPU, but is still responsive
    #  when we add touch
    time.sleep(0.05)

