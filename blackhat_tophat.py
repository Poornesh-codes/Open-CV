import cv2
import numpy as np
img = cv2.imread("image.jpg")
    # If image is not able in system,
if img is None:
    print("img file not able to load.")
# creat a matricx
kernel=np.ones((5, 5), dtype='uint8')
                # Morphological operations
tophat = cv2.morphologyEx(img, cv2.MORPH_TOPHAT, kernel)
blackhat = cv2.morphologyEx(img, cv2.MORPH_BLACKHAT, kernel)
# Display all images
cv2.imshow("Original",img)
cv2.imshow("Top-hat", tophat)
cv2.imshow("Black-hat",blackhat)
cv2.waitKey(0)
cv2.destroyAllWindows()
