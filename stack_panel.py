import displayio


class StackPanel(displayio.Group):
    def __init__(
        self,
        x=0,
        y=0,
        width=None,
        height=None,
        orientation="vertical",  # "vertical" or "horizontal"
        spacing=4,
        horizontal_alignment="left",  # "left", "center", or "right"
        vertical_alignment="center",  # "top", "center", or "bottom" (used in horizontal mode)
        padding=0,
        scale=1,
    ):
        super().__init__(x=x, y=y, scale=scale)
        self.width = width
        self.height = height
        self.orientation = orientation
        self.spacing = spacing
        self.horizontal_alignment = horizontal_alignment
        self.vertical_alignment = vertical_alignment
        self.padding = padding

    def _get_padding(self):
        if isinstance(self.padding, int):
            return (self.padding, self.padding, self.padding, self.padding)
        return self.padding

    def _get_size(self, item):
        """Returns (width, height) in pixels for Labels, TileGrids, shapes, and nested Groups."""
        if hasattr(item, "bounding_box"):
            s = getattr(item, "scale", 1)
            return item.bounding_box[2] * s, item.bounding_box[3] * s
        if hasattr(item, "tile_width") and hasattr(item, "width"):
            return item.tile_width * item.width, item.tile_height * item.height
        if isinstance(item, displayio.Group):
            if len(item) == 0:
                return 0, 0
            s = getattr(item, "scale", 1)
            max_r, max_b = 0, 0
            for child in item:
                cw, ch = self._get_size(child)
                max_r = max(max_r, child.x + cw)
                max_b = max(max_b, child.y + ch)
            return max_r * s, max_b * s
        if hasattr(item, "width") and hasattr(item, "height"):
            return item.width, item.height
        return 0, 0

    def append(self, item):
        super().append(item)
        self.reflow()

    def reflow(self):
        top, right, bottom, left = self._get_padding()

        if self.orientation == "horizontal":
            if self.height is not None:
                inner_h = self.height - top - bottom
            elif len(self) > 0:
                inner_h = max(self._get_size(item)[1] for item in self)
            else:
                inner_h = 0

            cursor_x = left
            for item in self:
                iw, ih = self._get_size(item)
                if self.vertical_alignment == "center":
                    y_pos = top + (inner_h - ih) // 2
                elif self.vertical_alignment == "bottom":
                    y_pos = top + (inner_h - ih)
                else:
                    y_pos = top

                self._set_pos(item, cursor_x, y_pos)
                cursor_x += iw + self.spacing
        else:
            if self.width is not None:
                inner_w = self.width - left - right
            elif len(self) > 0:
                inner_w = max(self._get_size(item)[0] for item in self)
            else:
                inner_w = 0

            cursor_y = top
            for item in self:
                iw, ih = self._get_size(item)
                if self.horizontal_alignment == "center":
                    x_pos = left + (inner_w - iw) // 2
                elif self.horizontal_alignment == "right":
                    x_pos = left + (inner_w - iw)
                else:
                    x_pos = left

                self._set_pos(item, x_pos, cursor_y)
                cursor_y += ih + self.spacing

    def _set_pos(self, item, x_pos, y_pos):
        if hasattr(item, "anchor_point"):
            item.anchor_point = (0.0, 0.0)
            item.anchored_position = (x_pos, y_pos)
        else:
            item.x = x_pos
            item.y = y_pos

