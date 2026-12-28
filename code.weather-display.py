import displayio
import gc
import time

import colors
from current_conditions import CurrentConditions
from display import Display
from wmo_icon import WmoIcon

disp = Display()
#disp.set_background(colors.RED)

# Setup the file as the bitmap data source
#bitmap = displayio.OnDiskBitmap("/icons/01d@4x.bmp")
#bitmap.pixel_shader.make_transparent(0)

# Create a TileGrid to hold the bitmap
#tile_grid = displayio.TileGrid(bitmap, pixel_shader=bitmap.pixel_shader)
#  note:  when the icon changes, we need to:
#         1.  bitmap.deinit()
#         2.  remove the tile_grid (otherwise, it will just display black)

# Create a Group to hold the TileGrid
tile_grid = WmoIcon("0", True, "4")
group = displayio.Group()
group.append(tile_grid)
disp.append(group)

time.sleep(1)

group.remove(tile_grid)
tile_grid.release()
tile_grid = None
tile_grid = WmoIcon("2", True, "4")
#new_bitmap = displayio.OnDiskBitmap("/icons/02d@4x.bmp")
#new_bitmap.pixel_shader.make_transparent(0)
#new_tile_grid = displayio.TileGrid(new_bitmap, pixel_shader=bitmap.pixel_shader)
group.append(tile_grid)

# the following is just bitmap.deinit() in CP 11
#tile_grid = None
#bitmap = None
#gc.collect()

#curr = CurrentConditions()
#disp.append(curr)

# Loop forever so you can enjoy your image
while True:
    pass
