import cv2
#i know about try except , still using if else :)
img = cv2.imread("image.jpg")
if img is None:
    print("error ,img ?")
else:
    #re sizing the image so that my img could fit in my window so to compare inpt and output
    resize=cv2.resize(img, (600,600))
    #ksize should be positive odd
    ksize=(7,7)
    sigmax=0
    sigmay=0
    blur = cv2.GaussianBlur(resize,ksize,sigmax)
    cv2.imshow("input",resize)
    cv2.imshow("output",blur)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
