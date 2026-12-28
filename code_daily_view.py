import displayio
import gc
import time

import colors
from current_conditions import CurrentConditions
from display import Display
from wmo_icon import WmoIcon
from view_daily import Daily

disp = Display()

disp.append(Daily(320, 240))
#disp.append(WmoIcon("0", True, "4"))

while True:
    pass

