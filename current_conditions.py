import displayio
import terminalio

from adafruit_display_shapes.line import Line
from adafruit_display_shapes.rect import Rect
from adafruit_display_text.label import Label

import colors


# maybe inherit from View?
# pass in data?
class CurrentConditions(displayio.Group):
    def __init__(self):
        super().__init__()
        self._wmo = 0

        self._init()

    @property
    def wmo_code(self):
        return 0
    @wmo_code.setter
    def wmo_code(self, value):
        pass
        #  tear down bitmap and bitmap tile
        #  create new

    def _init(self):
        fg = colors.WHITE

        # rect 1
        rect_1 = Rect(53, 75, 50, 50, outline=fg)
        self.append(rect_1)
        # string 2
        string_2 = Label(terminalio.FONT, text="Current Conditions", color=fg)
        string_2.x = 6
        string_2.y = 11
        self.append(string_2)
        # string 3
        string_3 = Label(terminalio.FONT, text="Oct 26, 10:45", color=fg)
        string_3.x = 237
        string_3.y = 10
        self.append(string_3)
        # string 4
        string_4 = Label(terminalio.FONT, text="68F", color=fg)
        string_4.x = 138
        string_4.y = 71
        string_4.scale = 4
        self.append(string_4)
        # string 5
        string_5 = Label(terminalio.FONT, text="Feels Like 66F", color=fg)
        string_5.x = 137
        string_5.y = 104
        self.append(string_5)
        # string 6
        string_6 = Label(terminalio.FONT, text="Partly Cloudy", color=fg)
        string_6.x = 137
        string_6.y = 122
        self.append(string_6)
        # string 7
        string_7 = Label(terminalio.FONT, text="Humidity 74%", color=fg)
        string_7.x = 53
        string_7.y = 147
        self.append(string_7)
        # line 8
        line_8 = Line(145, 140, 145, 151, color=0xFFFFFF)
        self.append(line_8)
        # string 9
        string_9 = Label(terminalio.FONT, text="Wind: 8 MPH SW", color=fg)
        string_9.x = 163
        string_9.y = 145
        self.append(string_9)

