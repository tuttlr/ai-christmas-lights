
import colorsys

import cv2
import numpy as np

from christmas_lights.hardware.simulator import SimulatedLEDController

NUM_PIXELS = 20
WIDTH = 1000
HEIGHT = 240
SPACING = 45


def render_leds(controller: SimulatedLEDController) -> np.ndarray:
    """Render the currently displayed LED frame."""

    image = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
    image[:] = (25, 25, 25)

    cv2.line(
        image,
        (50, 100),
        (50 + (NUM_PIXELS - 1) * SPACING, 100),
        (80, 80, 80),
        3,
    )

    for index, color in enumerate(controller.displayed_pixels):
        x = 50 + index * SPACING
        y = 100

        r, g, b = color

        cv2.circle(image, (x, y), 15, (80, 80, 80), -1)
        cv2.circle(image, (x, y), 12, (b, g, r), -1)

        cv2.putText(
            image,
            str(index),
            (x - 8, y + 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4,
            (200, 200, 200),
            1,
        )

    cv2.putText(
        image,
        f"Frame: {controller.frame_count}",
        (30, 200),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (220, 220, 220),
        1,
    )

    return image


def main():
    controller = SimulatedLEDController(NUM_PIXELS)
    frame = 0

    try:
        while True:
            for index in range(NUM_PIXELS):
                hue = (index / NUM_PIXELS + frame * 0.01) % 1.0

                rgb = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
                color = tuple(int(channel * 255) for channel in rgb)

                controller.set_pixel(index, color)

            controller.show()

            image = render_leds(controller)
            cv2.imshow("AI Christmas Lights - Simulator", image)

            frame += 1

            if cv2.waitKey(33) & 0xFF == ord("q"):
                break

    finally:
        controller.clear()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
