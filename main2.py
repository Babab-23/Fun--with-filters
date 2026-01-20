import cv2
import numpy as np

# Load image
image = cv2.imread("image.png")

if image is None:
    print("Error: Image not found!")
    exit()

image = cv2.resize(image, (1000, 700))

# Initial color intensities
red = 0
green = 0
blue = 0

print("==== REAL-TIME COLOR FILTER CONTROLS ====")
print("R / F  : Increase / Decrease RED")
print("G / T  : Increase / Decrease GREEN")
print("B / V  : Increase / Decrease BLUE")
print("O      : Reset filters")
print("S      : Save image")
print("Q      : Quit")

while True:
    # Copy original image
    filtered = image.copy()

    # Apply color intensity adjustments
    filtered[:, :, 2] = cv2.add(filtered[:, :, 2], red)    # Red
    filtered[:, :, 1] = cv2.add(filtered[:, :, 1], green)  # Green
    filtered[:, :, 0] = cv2.add(filtered[:, :, 0], blue)   # Blue

    # Display values on screen
    cv2.putText(filtered, f"RED: {red}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    cv2.putText(filtered, f"GREEN: {green}", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(filtered, f"BLUE: {blue}", (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    cv2.imshow("Real-Time Color Filters", filtered)

    key = cv2.waitKey(50) & 0xFF

    if key == ord('r'):
        red = min(red + 10, 255)
    elif key == ord('f'):
        red = max(red - 10, -255)

    elif key == ord('g'):
        green = min(green + 10, 255)
    elif key == ord('t'):
        green = max(green - 10, -255)

    elif key == ord('b'):
        blue = min(blue + 10, 255)
    elif key == ord('v'):
        blue = max(blue - 10, -255)

    elif key == ord('o'):
        red, green, blue = 0, 0, 0

    elif key == ord('s'):
        cv2.imwrite("saved_filtered_image.jpg", filtered)
        print("Image saved as saved_filtered_image.jpg")

    elif key == ord('q'):
        break

cv2.destroyAllWindows()
