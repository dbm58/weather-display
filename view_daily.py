import displayio
import terminalio

from adafruit_datetime import date
from adafruit_display_text.label import Label
from adafruit_display_shapes.rect import Rect
from adafruit_displayio_layout.layouts.grid_layout import GridLayout

import colors
from data_forecast import forecast
import icons
from wmo_icon import WmoIcon

class Daily(displayio.Group):
    def __init__(self, width, height):
        super().__init__()

        font = terminalio.FONT

        grid = GridLayout(
            x=0,
            y=0,
            width=width,
            height=height,
            grid_size=(7, 1),
            #divider_lines=True,
            divider_line_color=colors.BLACK
        );
        self.append(grid)

        dow = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

        daily = forecast['daily']
        for index, fcast_date in enumerate(daily['time']):
            dt = date.fromisoformat(fcast_date)
            max_temp = daily['temperature_2m_max'][index]
            min_temp = daily['temperature_2m_min'][index]
            wmo_code = daily['weather_code'][index]
            precip = daily['precipitation_probability_max'][index]

            card = StackPanel(
                width=grid.cell_size_pixels[0],
                horizontal_alignment='center',
                spacing=0,
                padding=(50,0,0,0))
            card.append(Label(font, text=dow[dt.weekday()], color=colors.WHITE))
            card.append(WmoIcon(f'{wmo_code}', True, "1")) # daily code
            card.append(Label(font, text=f'{max_temp:.1f}', color=colors.ORANGE))
            card.append(Label(font, text=f'{min_temp:.1f}', color=colors.LTBLUE))
            card.append(Label(font, text=f'{precip:.1f}', color=colors.LTBLUE))
            card.append(icons.raindrop())
            grid.add_content(
                card,
                grid_position=(index, 0),
                cell_size=(1, 1)
                )
        grid.layout_cells()

class StackPanel(displayio.Group):
    def __init__(
        self,
        x=0,
        y=0,
        width=None,
        spacing=4,
        horizontal_alignment="left",
        padding=0,
        scale=1,
    ):
        super().__init__(x=x, y=y, scale=scale)
        self.width = width
        self.spacing = spacing
        self.horizontal_alignment = horizontal_alignment
        self.padding = padding  # int or (top, right, bottom, left)
        self._next_y = self._get_padding()[0]

    def _get_padding(self):
        """Returns (top, right, bottom, left) padding values."""
        if isinstance(self.padding, int):
            return (self.padding, self.padding, self.padding, self.padding)
        return self.padding

    def append(self, item):
        super().append(item)
        if self.width is None and self.horizontal_alignment != "left":
            self.reflow()
        else:
            top, right, _, left = self._get_padding()
            inner_w = (self.width - left - right) if self.width is not None else 0
            self._position_item(item, self._next_y, inner_w, left)
            self._next_y += self._get_size(item)[1] + self.spacing

    def _get_size(self, item):
        """Returns (width, height) in pixels for Labels, TileGrids, and shapes."""
        if hasattr(item, "bounding_box"):
            scale = getattr(item, "scale", 1)
            return item.bounding_box[2] * scale, item.bounding_box[3] * scale
        if hasattr(item, "tile_width") and hasattr(item, "width"):
            return item.tile_width * item.width, item.tile_height * item.height
        if hasattr(item, "width") and hasattr(item, "height"):
            return item.width, item.height
        return 0, 0

    def _position_item(self, item, y_pos, inner_width, left_pad):
        item_w, _ = self._get_size(item)

        if self.horizontal_alignment == "center":
            x_pos = left_pad + (inner_width - item_w) // 2
        elif self.horizontal_alignment == "right":
            x_pos = left_pad + (inner_width - item_w)
        else:
            x_pos = left_pad

        if hasattr(item, "anchor_point"):
            item.anchor_point = (0.0, 0.0)
            item.anchored_position = (x_pos, y_pos)
        else:
            item.x = x_pos
            item.y = y_pos

    def reflow(self):
        """Recalculate x and y positions when text, bitmaps, or padding change."""
        top, right, _, left = self._get_padding()

        if self.width is not None:
            inner_w = self.width - left - right
        elif len(self) > 0:
            inner_w = max(self._get_size(item)[0] for item in self)
        else:
            inner_w = 0

        self._next_y = top
        for item in self:
            self._position_item(item, self._next_y, inner_w, left)
            self._next_y += self._get_size(item)[1] + self.spacing

