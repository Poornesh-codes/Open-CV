import cv2
# read thevideo from webcam
cap=cv2.VideoCapture(0) # 0 is for default webcam,
if not cap.isOpened():
    print("error : not  connected to webcam")
else:
    while cap.isOpened():
        _,frame=cap.read()
        cv2.imshow("LIVE WEBCAM",frame)
        if cv2.waitKey(10)==ord("p"): #when type 'p' exit()
            break
cv2.destroyAllWindows()
