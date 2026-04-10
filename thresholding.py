import cv2
import numpy as np
try:
    img = cv2.imread("image.jpg")

    # IF–ELSE to check if the image is loaded
    if img is None:
        raise FileNotFoundError("Error: Image not found or cannot be loaded.")
    else:
        threshold_value = 200
        # Apply binary threshold
        _, img_thresholded = cv2.threshold(img, threshold_value, 255, cv2.THRESH_BINARY)
        # Display the results
        cv2.imshow("Original Image", img)
        cv2.imshow("Binary Threshold Image", img_thresholded)

        cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
        cv2.destroyAllWindows()