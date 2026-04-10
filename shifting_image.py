import cv2
import numpy as np
try:

    img = cv2.imread("image.jpg", cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError("Error: Image not found.")
    else:
        rows=img.shape[0]
        cols=img.shape[1]   
        s = np.float32([[1, 0, 100],[0, 1, 50]])
        shifted_img = cv2.warpAffine(img, s, (cols, rows))
        cv2.imshow("Original Image", img)
        cv2.imshow("Shifted Image", shifted_img)
        cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
        cv2.destroyAllWindows()