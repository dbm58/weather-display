import time
import board
import displayio
import terminalio

from adafruit_display_text.bitmap_label import Label as BitmapLabel
from adafruit_displayio_layout.layouts.page_layout import PageLayout

from header_bar import HeaderBar
from page_indicator import PageIndicator


display = board.DISPLAY
W, H = display.width, display.height
PAD = 6

main_group = displayio.Group()

# --- 1. Top Header Bar (Left, Center, Right Labels) ---
header = HeaderBar(
    width=display.width,
    left_text='BLE',
    center_text='Dashboard',
    right_text='11:41',
)
main_group.append(header)
header.left_label.scale = 4
header.reflow()
HEADER_HEIGHT = header.height


# --- 2. Middle Area (PageLayout) ---
page_layout = PageLayout(x=0, y=HEADER_HEIGHT)
main_group.append(page_layout)

# Add your views (each can be a StackPanel, Group, Label, etc.)
for i in range(4):
    view = displayio.Group()
    view_lbl = BitmapLabel(
        terminalio.FONT,
        text=f"View {i + 1}",
        scale=2,
        color=0xFFFFFF,
        anchor_point=(0.5, 0.5),
        anchored_position=(W // 2, (H - HEADER_HEIGHT - 24) // 2),
    )
    view.append(view_lbl)
    page_layout.add_content(view, page_name=f"view_{i + 1}")


# --- 3. Bottom-Center Page Indicator ---
indicator = PageIndicator(num_pages=len(page_layout.page_content_list), radius=4, spacing=14)
indicator.x = (W - indicator.width) // 2
indicator.y = H - (indicator.radius * 2) - PAD
main_group.append(indicator)

display.root_group = main_group

# --- 4. Non-Blocking Page Cycler (Ready for Pause / Next / Prev) ---
page_interval = 5.0  # Seconds per view
paused = False
last_switch = time.monotonic()


def go_next_page():
    global last_switch
    page_layout.next_page(loop=True)
    indicator.current_page = page_layout.showing_page_index
    last_switch = time.monotonic()


def go_prev_page():
    global last_switch
    page_layout.previous_page(loop=True)
    indicator.current_page = page_layout.showing_page_index
    last_switch = time.monotonic()


while True:
    now = time.monotonic()
    if not paused and (now - last_switch) >= page_interval:
        go_next_page()

    # Future touch/button handlers can simply call:
    # paused = not paused
    # go_next_page()
    # go_prev_page()

