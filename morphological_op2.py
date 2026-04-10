import cv2
import numpy as np
#using try-except error handling.
try:
    img = cv2.imread("image.jpg")
    if img is None:
        raise FileNotFoundError("Image file not found")
    width = 500
    height = 450
    resized_img = cv2.resize(img, (width, height))

    kernel = np.ones((5, 5), dtype='uint8')

    # Morphological operations
    opening = cv2.morphologyEx(resized_img, cv2.MORPH_OPEN, kernel) 
    closing = cv2.morphologyEx(resized_img, cv2.MORPH_CLOSE, kernel)

    cv2.imshow("Original", resized_img)
    cv2.imshow("Opening", opening)
    cv2.imshow("Closing", closing)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

except FileNotFoundError as e:
    print(e)

except Exception as e:
    print("An unexpected error occurred:", e)