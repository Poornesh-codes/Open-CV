import cv2 #importing the library opencv
try:

    img =cv2.imread("image.jpg") # we can pass the path of image
    # used image.jpg
    if img is None: #just to handle error
        raise FileNotFoundError("Error: Image not found")
    else:
        cv2.imshow("thunder breathing",img)
    cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    cv2.destroyAllWindows()