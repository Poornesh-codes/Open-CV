import cv2
import numpy as np

try:
    img = cv2.imread("image.jpg")

    # If image is not found, raise an error
    if img is None:
        raise FileNotFoundError("Image file not found ")

    # Resize to fixed width & height
    width = 500
    height = 450
    resized_img = cv2.resize(img, (width, height))

    # Create a 5x5 kernel
    kernel = np.ones((5, 5), dtype='uint8')

    # Morphological operations
    gradient = cv2.morphologyEx(resized_img, cv2.MORPH_GRADIENT, kernel)

    # Display all images
    cv2.imshow("Original", resized_img)
    cv2.imshow("Gradient", gradient)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()

except FileNotFoundError as e:
    print(e)

except Exception as e:
    print("An unexpected error occurred:", e)