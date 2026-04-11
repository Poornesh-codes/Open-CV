import cv2
import numpy as np
# Read the image
img= cv2.imread("image.jpg", cv2.IMREAD_COLOR)
# img =np.zeros((600,800, 3), dtype=np.uint8)  to create black background
#img.fill(255)
    if img is None:
        print("error: Image not found.")
    # to draw line
    cv2.line(img, (0,0),(150,150),(255,0,0),2)
# to drw circle
    cv2.circle(img, (300, 200),30,(255,0,0),2) 
# Draw a rectangle
    cv2.rectangle(img,(50,50),(150, 150),(200,0,200),2)
    pts_poly =np.array([[10, 250],[100, 300],[200,250],[500,300]], np.int32) #polygon coordinates
                # Draw polygon
    cv2.polylines(img, [pts_poly], True, (0, 255, 255), 3)
    font=cv2.FONT_HERSHEY_SCRIPT_COMPLEX
    cv2.putText(img, "OpenCV", (200,300), font, 3, (255, 255, 0),8,cv2.LINE_AA)
    cv2.imshow("image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
