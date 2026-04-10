import cv2 #importing
import numpy as np 
try:
    img=cv2.imread("image.jpg",0)
    if img is None:
        raise FileNotFoundError("Error: Image not found or cannot be loaded.")
    #resize the image
    resize=cv2.resize(img,(500,500))
    min_threshold=100
    max_threshold=200
    #applying canny edge detection
    edges=cv2.Canny(resize,min_threshold,max_threshold)
    cv2.imshow("Original Image",resize)
    cv2.imshow("Canny Edges",edges)
    cv2.waitKey(0)
    
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    cv2.destroyAllWindows()