import board
import displayio


class DisplayBase:
    def __init__(self):
        # Use object.__setattr__ to avoid triggering our custom __setattr__
        object.__setattr__(self, "_display", board.DISPLAY)

    @property
    def root_group(self):
        return self._display.root_group

    @root_group.setter
    def root_group(self, group):
        self._display.root_group = group

    # 1. Add custom helper methods
    def clear(self):
        self._display.root_group = displayio.Group()

    def set_brightness_percent(self, percent):
        self._display.brightness = max(0.0, min(1.0, percent / 100.0))

    # 2. Forward attribute reads (width, height, root_group, refresh, etc.)
    def __getattr__(self, name):
        return getattr(self._display, name)

    # 3. Forward attribute writes (root_group = ..., brightness = ..., rotation = ...)
    def __setattr__(self, name, value):
        if name == "_display":
            object.__setattr__(self, name, value)
        else:
            setattr(self._display, name, value)
