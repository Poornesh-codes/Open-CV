import cv2
import numpy as np
# to understand the opening ,closing used resize so to fit in my window ,makes comparing easly.
img = cv2.imread("image.jpg")
if img is None:
    print("image not in system")
w= 500
ht=450
rimg = cv2.resize(img,(w,ht))
kernel = np.ones((5, 5), dtype='uint8')
 # Morphological operations
opening = cv2.morphologyEx(rimg,cv2.MORPH_OPEN,kernel) 
closing = cv2.morphologyEx(rimg,cv2.MORPH_CLOSE,kernel)
#o/p
cv2.imshow(" oRiginal[img]", rimg)
cv2.imshow("Opening",opening)
cv2.imshow("closing",closing)
cv2.waitKey(0)
cv2.destroyAllWindows()
