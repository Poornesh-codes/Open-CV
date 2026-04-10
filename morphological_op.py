import cv2        # Import OpenCV
import numpy as np  # Import NumPy for kernel creation
img = cv2.imread("image.jpg")
try:
    if img is None:
        print("Error: Image not found")
        exit()
    width = img.shape[1]
    height = img.shape[0]
    resized = cv2.resize(img, (width, height))
    kernel = np.ones((5, 5), dtype='uint8') #uint8 is a data type that can hold values from 0 to 255
    erosion = cv2.erode(resized, kernel, iterations=1) #kernel is a matrix of each pixel of order 5*5
    dilation = cv2.dilate(resized, kernel, iterations=1)
    cv2.imshow("Original", resized)
    cv2.imshow("Erosion", erosion)
    cv2.imshow("Dilation", dilation)
    cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    cv2.destroyAllWindows()