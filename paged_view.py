import displayio
import terminalio

from adafruit_display_shapes.circle import Circle
from adafruit_displayio_layout.layouts.page_layout import PageLayout

from header_bar import HeaderBar
from page_indicator import PageIndicator


class PagedView(displayio.Group):
    def __init__(
        self,
        width,
        height,
        pages=None,
        x=0,
        y=0,
        header=None,
        show_indicator=True,
        indicator_padding=6,
        indicator_radius=4,
        indicator_spacing=14,
        loop=True,
    ):
        super().__init__(x=x, y=y)
        self._width = width
        self._height = height
        self._loop = loop
        self._show_indicator = show_indicator
        self._indicator_padding = indicator_padding

        # 1. Build/normalize optional header
        self.header = self._build_header(header)
        header_h = 0
        if self.header is not None:
            self.append(self.header)
            header_h = self._get_header_height(self.header)

        # 2. Create PageLayout below header
        self.page_layout = PageLayout(x=0, y=header_h)
        self.append(self.page_layout)

        # 3. Create PageIndicator at bottom-center of this component's bounds
        self.indicator = PageIndicator(
            num_pages=0,
            radius=indicator_radius,
            spacing=indicator_spacing,
        )
        if self._show_indicator:
            self.append(self.indicator)

        # 4. Populate initial pages
        if pages:
            for i, page in enumerate(pages):
                self.add_page(page, page_name=f"page_{i}")

    def _build_header(self, header):
        """Accepts None, HeaderBar, a list/tuple of strings, or a list/tuple of Labels."""
        if header is None:
            return None

        if isinstance(header, HeaderBar):
            return header

        if isinstance(header, (list, tuple)):
            # Pad short sequences like [None, 'Dashboard'] to 3 slots
            slots = list(header) + [None] * (3 - len(header))
            left, center, right = slots[0], slots[1], slots[2]

            # Case A: Sequence of strings / None -> wrap in HeaderBar
            if all(item is None or isinstance(item, str) for item in (left, center, right)):
                return HeaderBar(
                    width=self._width,
                    left_text=left or "",
                    center_text=center or "",
                    right_text=right or "",
                )

            # Case B: Sequence of pre-built Label / BitmapLabel objects
            group = displayio.Group()
            anchors = [(0.0, 0.0, 6), (0.5, 0.0, self._width // 2), (1.0, 0.0, self._width - 6)]
            for item, (ax, ay, px) in zip((left, center, right), anchors):
                if item is not None:
                    if hasattr(item, "anchor_point"):
                        item.anchor_point = (ax, ay)
                        item.anchored_position = (px, 6)
                    else:
                        item.x = px
                        item.y = 6
                    group.append(item)
            return group

        raise TypeError("header must be None, HeaderBar, or a list/tuple of strings or Labels")

    def _get_header_height(self, header_obj):
        if hasattr(header_obj, "height"):
            return header_obj.height
        # Fallback if header is a plain Group of Labels
        max_h = 0
        for child in header_obj:
            if hasattr(child, "bounding_box"):
                scale = getattr(child, "scale", 1)
                max_h = max(max_h, child.bounding_box[3] * scale)
        return max_h + 12 if max_h > 0 else 0

    def _layout_indicator(self):
        self.indicator.x = (self._width - self.indicator.width) // 2
        self.indicator.y = self._height - self.indicator.height - self._indicator_padding
        self.indicator.hidden = not self._show_indicator or len(self.page_layout.page_content_list) <= 1

    @property
    def width(self):
        return self._width

    @property
    def height(self):
        return self._height

    @property
    def content_height(self):
        """Available vertical pixels between header and page indicator."""
        header_h = self._get_header_height(self.header) if self.header else 0
        footer_h = (
            (self.indicator.height + self._indicator_padding * 2)
            if (self._show_indicator and len(self.page_layout.page_content_list) > 1)
            else 0
        )
        return self._height - header_h - footer_h

    @property
    def current_page(self):
        return self.page_layout.showing_page_index

    @current_page.setter
    def current_page(self, index):
        self.show_page(index)

    def add_page(self, content, page_name=None):
        name = page_name or f"page_{len(self.page_layout.page_content_list)}"
        self.page_layout.add_content(content, page_name=name)
        self.indicator.set_page_count(len(self.page_layout.page_content_list))
        self.indicator.current_page = self.page_layout.showing_page_index
        self._layout_indicator()

    def next_page(self):
        self.page_layout.next_page(loop=self._loop)
        self.indicator.current_page = self.page_layout.showing_page_index

    def previous_page(self):
        self.page_layout.previous_page(loop=self._loop)
        self.indicator.current_page = self.page_layout.showing_page_index

    def show_page(self, page_index=None, page_name=None):
        self.page_layout.show_page(page_index=page_index, page_name=page_name)
        self.indicator.current_page = self.page_layout.showing_page_index

