import displayio
import terminalio

from adafruit_datetime import date
from adafruit_display_text.label import Label
from adafruit_display_text.bitmap_label import Label as BitmapLabel
from adafruit_display_shapes.rect import Rect
from adafruit_displayio_layout.layouts.grid_layout import GridLayout

import colors
from data_forecast import forecast
from icons import icons
from stack_panel import StackPanel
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
            card.append(Label(font, text=' ', color=colors.BLACK))

            precip_row = StackPanel(
                orientation="horizontal",
                spacing=3,
                vertical_alignment="center")
            precip_lbl = BitmapLabel(
                terminalio.FONT, text=f'{precip}%', color=colors.LTBLUE)
            precip_row.append(icons.raindrop)
            precip_row.append(precip_lbl)
            card.append(precip_row)

            grid.add_content(
                card,
                grid_position=(index, 0),
                cell_size=(1, 1)
                )
        grid.layout_cells()

