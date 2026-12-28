import board
import displayio
import os

from adafruit_pyportal import PyPortal

class Display():
    def __init__(self):
        #displayio.release_displays()

        self._pyportal = PyPortal()
        self._display = self._pyportal
        #board.DISPLAY.root_group = displayio.Group()
        #dump_props(self._display.peripherals)

    @property
    def center(self):
        return (int(self.width / 2), int(self.height / 2))

    def append(self, obj):
        self._display.root_group.append(obj)

    def pause_refresh(self):
        class Pauser:
            def __init__(self, display):
                self.display = display
            def __enter__(self):
                self.prev_refresh_value = self.display.refresh
                self.display.refresh = False
            def __exit__(self, exc_type, exc_value, exc_tb):
                self.display.refresh = self.prev_refresh_value
        return Pauser(self)

    def set_background(self, color):
        self._display.set_background(color)

    @property
    def width(self):
        return board.DISPLAY.width

    @property
    def height(self):
        return board.DISPLAY.height

#  Utility to display all values of an object; belongs in util.py, or something
def dump_props(obj):
    for attr in dir(obj):
        # Skip private and dunder attributes
        if attr.startswith("_"):
            continue
        try:
            val = getattr(obj, attr)
            # Skip methods/functions so you only see properties & values
            if not callable(val):
                print(f"{attr}: {val}")
        except Exception as e:  #noqa BLE001
            # Catch properties that raise errors when read (e.g. write-only or uninitialized hardware)
            print(f"{attr}: <Error: {e}>")
