
from abc import ABC, abstractmethod

RGB = tuple[int, int, int]


class LEDController(ABC):
    """Abstract interface for controlling addressable LEDs."""

    def __init__(self, num_pixels: int):
        if num_pixels <= 0:
            raise ValueError("Number of pixels must be positive.")

        self.num_pixels = num_pixels

    @abstractmethod
    def set_pixel(self, index: int, color: RGB) -> None:
        """Set the color of an individual LED."""
        pass

    @abstractmethod
    def get_pixel(self, index: int) -> RGB:
        """Return the buffered color of an individual LED."""
        pass

    @abstractmethod
    def fill(self, color: RGB) -> None:
        """Set all LEDs to the same color."""
        pass

    @abstractmethod
    def show(self) -> None:
        """Display the current LED buffer."""
        pass

    def clear(self) -> None:
        """Turn all LEDs off."""
        self.fill((0, 0, 0))
        self.show()

    def _validate_index(self, index: int) -> None:
        if not 0 <= index < self.num_pixels:
            raise IndexError(f"Invalid pixel index: {index}")

    def _validate_color(self, color: RGB) -> None:
        if len(color) != 3:
            raise ValueError("Color must contain three RGB channels.")

        if not all(
            type(channel) is int and 0 <= channel <= 255
            for channel in color
        ):
            raise ValueError("RGB channels must be integers from 0 to 255.")
