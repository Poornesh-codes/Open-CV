import cv2
import numpy as np

try:
    img = cv2.imread("image.jpg")
    # If image is not found, raise an error
    if img is None:
        raise FileNotFoundError("Image file not found or unable to load.")
    
    
    width = img.shape[1]   
    height = img.shape[0]   
    resized_img = cv2.resize(img, (width, height))

    # Create a 5x5 kernel
    kernel = np.ones((5, 5), dtype='uint8')

    # Morphological operations
    tophat = cv2.morphologyEx(resized_img, cv2.MORPH_TOPHAT, kernel)
    blackhat = cv2.morphologyEx(resized_img, cv2.MORPH_BLACKHAT, kernel)

    # Display all images
    cv2.imshow("Original", resized_img)
    cv2.imshow("Top-hat", tophat)
    cv2.imshow("Black-hat", blackhat)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

except FileNotFoundError as e:
    print(e)

except Exception as e:
    print("An unexpected error occurred:", e)
