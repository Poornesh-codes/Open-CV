import cv2 
img =cv2.imread("image.jpg",0) #we opening the image in gray mode
# used same image.jpg
try:
    if img is None: 
        raise FileNotFoundError("Image not found")
    else:
        cv2.imshow("thunder breathing",img)
    cv2.waitKey(0)
    
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    cv2.destroyAllWindows()