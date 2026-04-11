import cv2
import numpy as np
    # Read image in color
img = cv2.imread("image.jpg", cv2.IMREAD_COLOR)
if img is None:
    print("error: Image not found")
else:
    # Get image dimensions
    rows=img.shape[0]
    cols=img.shape[1]
        # Center of rotation
    centre = (cols / 2, rows / 2)
    angle = 90
    rotate = cv2.getRotationMatrix2D(centre, angle=angle, scale=1)#The 2x3 translation matrix
        # Apply the rotation
    rotated = cv2.warpAffine(img, rotate, (cols, rows))
        # Display result
    cv2.imshow("Rotated Image", rotated)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
