import displayio
import terminalio

from adafruit_display_text.bitmap_label import Label as BitmapLabel


class HeaderBar(displayio.Group):
    def __init__(
        self,
        width,
        x=0,
        y=0,
        padding=6,
        font=terminalio.FONT,
        left_text="",
        center_text="",
        right_text="",
        left_color=0xAAAAAA,
        center_color=0xFFFFFF,
        right_color=0x00FF88,
        scale=1,
        vertical_alignment="center",
    ):
        super().__init__(x=x, y=y)
        self._width = width
        self._padding = padding
        self.vertical_alignment = vertical_alignment

        self.left_label = BitmapLabel(
            font,
            text=left_text,
            color=left_color,
            scale=scale,
        )

        self.center_label = BitmapLabel(
            font,
            text=center_text,
            color=center_color,
            scale=scale,
        )

        self.right_label = BitmapLabel(
            font,
            text=right_text,
            color=right_color,
            scale=scale,
        )

        self.append(self.left_label)
        self.append(self.center_label)
        self.append(self.right_label)

        self.reflow()

    @property
    def width(self):
        return self._width

    @property
    def height(self):
        """Total pixel height including top and bottom padding."""
        max_h = max(
            self.left_label.bounding_box[3] * self.left_label.scale,
            self.center_label.bounding_box[3] * self.center_label.scale,
            self.right_label.bounding_box[3] * self.right_label.scale,
        )
        return max_h + (self._padding * 2)

    @property
    def vertical_alignment(self):
        return self._vertical_alignment
    @vertical_alignment.setter
    def vertical_alignment(self, value):
        self._vertical_alignment = value
        self.reflow

    @property
    def left_text(self):
        return self.left_label.text
    @left_text.setter
    def left_text(self, value):
        self.left_label.text = value

    @property
    def center_text(self):
        return self.center_label.text
    @center_text.setter
    def center_text(self, value):
        self.center_label.text = value

    @property
    def right_text(self):
        return self.right_label.text
    @right_text.setter
    def right_text(self, value):
        self.right_label.text = value

    def reflow(self):
        """Recalculate label anchors and positions (call after changing
           scale or font)."""
        if self._vertical_alignment == "center":
            anchor_y = 0.5
            pos_y = self.height // 2
        else:
            anchor_y = 0.0
            pos_y = self._padding

        self.left_label.anchor_point = (0.0, anchor_y)
        self.left_label.anchored_position = (self._padding, pos_y)

        self.center_label.anchor_point = (0.5, anchor_y)
        self.center_label.anchored_position = (self._width // 2, pos_y)

        self.right_label.anchor_point = (1.0, anchor_y)
        self.right_label.anchored_position = (self._width - self._padding, pos_y)
