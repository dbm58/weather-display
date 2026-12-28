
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

