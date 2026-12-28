import displayio

from adafruit_display_shapes.circle import Circle


class PageIndicator(displayio.Group):
    def __init__(
        self,
        num_pages,
        x=0,
        y=0,
        radius=4,
        spacing=12,
        active_color=0xFFFFFF,
        inactive_color=0x444444,
        outline_color=0x888888,
    ):
        super().__init__(x=x, y=y)
        self.radius = radius
        self.spacing = spacing
        self.active_color = active_color
        self.inactive_color = inactive_color
        self.outline_color = outline_color
        self._current_page = 0
        self.set_page_count(num_pages)

    def set_page_count(self, num_pages):
        """Rebuild dots dynamically when pages are added or removed."""
        while len(self) > 0:
            self.pop()

        for i in range(num_pages):
            dot = Circle(
                x0=i * self.spacing,
                y0=0,
                r=self.radius,
                fill=self.active_color if i == self._current_page else self.inactive_color,
                outline=self.outline_color,
            )
            self.append(dot)

    @property
    def width(self):
        if len(self) == 0:
            return 0
        return (len(self) - 1) * self.spacing + (self.radius * 2) + 1

    @property
    def height(self):
        return (self.radius * 2) + 1

    @property
    def current_page(self):
        return self._current_page

    @current_page.setter
    def current_page(self, index):
        if 0 <= index < len(self):
            self[self._current_page].fill = self.inactive_color
            self._current_page = index
            self[self._current_page].fill = self.active_color

