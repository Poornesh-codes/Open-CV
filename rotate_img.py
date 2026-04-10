import cv2
import numpy as np
try:

    # Read image in color
    img = cv2.imread("image.jpg", cv2.IMREAD_COLOR)

    if img is None:
        raise FileNotFoundError("Error: Image not found or cannot be loaded.")
    else:
        # Get image dimensions
        rows=img.shape[0]
        cols=img.shape[1]
        # Center of rotation
        centre = (cols / 2, rows / 2)
        angle = 90
        rotate = cv2.getRotationMatrix2D(centre, angle=angle, scale=1)
        # Apply the rotation
        rotated = cv2.warpAffine(img, rotate, (cols, rows))

        # Display result
        cv2.imshow("Rotated Image", rotated)
        cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
        cv2.destroyAllWindows()