import cv2
try:
    img = cv2.imread("image.jpg")
    if img is None:
        raise FileNotFoundError("Error: Image not found or cannot be loaded.")

    # output of the image (img)
    cv2.imshow("thunder breathing", img)
    # Saving the image as new .jpg file (zenitsu.jpg)
    cv2.imwrite("zenitsu.jpg", img)
    cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)    
except Exception as e:
    print(f"An unexpected error occurred: {e}")    
finally:
    cv2.destroyAllWindows()
