import cv2        # Import OpenCV
import numpy as np  # Import NumPy for kernel creation
img = cv2.imread("image.jpg")
if img is None:
    print("Error: Image not found")
kernel = np.ones((5, 5), dtype='uint8') #matrix ,ones
erosion = cv2.erode(img, kernel, iterations=1) 
dilation = cv2.dilate(img, kernel, iterations=1)
cv2.imshow("Original",img)
cv2.imshow("Erosion", erosion)
cv2.imshow("Dilation", dilation)
cv2.waitKey(0)
cv2.destroyAllWindows()
