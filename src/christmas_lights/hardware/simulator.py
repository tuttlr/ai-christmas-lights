
from christmas_lights.hardware.led_controller import RGB, LEDController


class SimulatedLEDController(LEDController):
    """Simulate an addressable LED strand without physical hardware."""

    def __init__(self, num_pixels: int = 20):
        super().__init__(num_pixels)

        self._pixels: list[RGB] = [(0, 0, 0)] * num_pixels
        self._displayed_pixels: list[RGB] = self._pixels.copy()
        self._frame_count = 0

    def set_pixel(self, index: int, color: RGB) -> None:
        self._validate_index(index)
        self._validate_color(color)

        self._pixels[index] = tuple(color)

    def get_pixel(self, index: int) -> RGB:
        self._validate_index(index)

        return self._pixels[index]

    def fill(self, color: RGB) -> None:
        self._validate_color(color)

        self._pixels = [tuple(color)] * self.num_pixels

    def show(self) -> None:
        self._displayed_pixels = self._pixels.copy()
        self._frame_count += 1

    @property
    def pixels(self) -> list[RGB]:
        """Return a copy of the current pixel buffer."""
        return self._pixels.copy()

    @property
    def displayed_pixels(self) -> list[RGB]:
        """Return the most recently displayed frame."""
        return self._displayed_pixels.copy()

    @property
    def frame_count(self) -> int:
        return self._frame_count
