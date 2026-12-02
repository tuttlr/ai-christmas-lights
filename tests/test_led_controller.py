
import pytest

from christmas_lights.hardware.simulator import SimulatedLEDController


@pytest.fixture
def controller():
    return SimulatedLEDController(num_pixels=20)


def test_initialization(controller):
    assert controller.num_pixels == 20
    assert controller.pixels == [(0, 0, 0)] * 20
    assert controller.frame_count == 0


def test_set_pixel(controller):
    controller.set_pixel(5, (255, 0, 0))

    assert controller.get_pixel(5) == (255, 0, 0)
    assert controller.get_pixel(4) == (0, 0, 0)


def test_fill(controller):
    controller.fill((0, 255, 0))

    assert controller.pixels == [(0, 255, 0)] * 20


def test_show(controller):
    controller.set_pixel(0, (255, 0, 0))

    assert controller.displayed_pixels[0] == (0, 0, 0)

    controller.show()

    assert controller.displayed_pixels[0] == (255, 0, 0)
    assert controller.frame_count == 1


def test_clear(controller):
    controller.fill((255, 255, 255))
    controller.show()
    controller.clear()

    assert controller.pixels == [(0, 0, 0)] * 20
    assert controller.displayed_pixels == [(0, 0, 0)] * 20


@pytest.mark.parametrize("index", [-1, 20, 100])
def test_invalid_index(controller, index):
    with pytest.raises(IndexError):
        controller.set_pixel(index, (255, 0, 0))


@pytest.mark.parametrize(
    "color",
    [
        (-1, 0, 0),
        (256, 0, 0),
        (255, 255),
        (255, 255, 255, 255),
        (1.5, 0, 0),
        (True, 0, 0),
    ],
)
def test_invalid_color(controller, color):
    with pytest.raises(ValueError):
        controller.set_pixel(0, color)


def test_invalid_pixel_count():
    with pytest.raises(ValueError):
        SimulatedLEDController(num_pixels=0)


def test_buffer_is_encapsulated(controller):
    pixels = controller.pixels
    pixels[0] = (255, 0, 0)

    assert controller.get_pixel(0) == (0, 0, 0)


def test_displayed_frame_is_encapsulated(controller):
    pixels = controller.displayed_pixels
    pixels[0] = (255, 0, 0)

    assert controller.displayed_pixels[0] == (0, 0, 0)
