import cv2
import numpy as np
img = cv2.imread("image.jpg")

    # IF–ELSE to check if the image is loaded
if img is None:
    print("no image")
else:
    t_val = 200 # threshold value Where ever the color limit is 200 it turned to white 
    _,binary_thres = cv2.threshold(img,t_val, 255,cv2.THRESH_BINARY)
        # output
    cv2.imshow("Original Image", img)
    cv2.imshow("Binary Threshold Image", binary_thres)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
