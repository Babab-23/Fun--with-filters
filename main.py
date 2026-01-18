import cv2
import numpy as np

def apply_color_filter(image, filter_type):
    """
    Apply the specified color filter to the image.
    """
    filtered_image = image.copy()

    if filter_type == "original":
        return filtered_image

    elif filter_type == "red_tint":
        # Remove blue and green channels
        filtered_image[:, :, 0] = 0  # Blue
        filtered_image[:, :, 1] = 0  # Green

    elif filter_type == "blue_tint":
        # Remove red and green channels
        filtered_image[:, :, 1] = 0  # Green
        filtered_image[:, :, 2] = 0  # Red

    elif filter_type == "green_tint":
        # Remove blue and red channels
        filtered_image[:, :, 0] = 0  # Blue
        filtered_image[:, :, 2] = 0  # Red

    elif filter_type == "increase_red":
        # Increase red intensity
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], 50)

    elif filter_type == "decrease_blue":
        # Decrease blue intensity
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], 50)

    return filtered_image


# Load the image
image_path = "image.png"  # Image must be in same folder
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found!")
    exit()

# Resize image
image = cv2.resize(image, (1200, 800))

filter_type = "original"

print("Press the following keys to apply filters:")
print("o - Original")
print("r - Red Tint")
print("b - Blue Tint")
print("g - Green Tint")
print("i - Increase Red Intensity")
print("d - Decrease Blue Intensity")
print("q - Quit")

while True:
    filtered = apply_color_filter(image, filter_type)
    cv2.imshow("Fun with Filters", filtered)

    key = cv2.waitKey(0) & 0xFF

    if key == ord('o'):
        filter_type = "original"
    elif key == ord('r'):
        filter_type = "red_tint"
    elif key == ord('b'):
        filter_type = "blue_tint"
    elif key == ord('g'):
        filter_type = "green_tint"
    elif key == ord('i'):
        filter_type = "increase_red"
    elif key == ord('d'):
        filter_type = "decrease_blue"
    elif key == ord('q'):
        break

cv2.destroyAllWindows()
