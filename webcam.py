import cv2
# read the video from webcam
try:
    cap=cv2.VideoCapture(0) # 0 is for default webcam,
    if not cap.isOpened():
        raise ValueError("Error: Could not open webcam.")
    else:
        while cap.isOpened():
            _,frame=cap.read()
            cv2.imshow("LIVE WEBCAM",frame)
            if cv2.waitKey(10)==ord("p"):
                break
except ValueError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
        cv2.destroyAllWindows()
