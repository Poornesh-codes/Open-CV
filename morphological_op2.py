import cv2
import numpy as np
# to understand the opening ,closing used resize so to fit in my window ,makes comparing easly.
img = cv2.imread("image.jpg")
if img is None:
    print("image not in system")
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
