import cv2
# Load the video
try:
    video = cv2.VideoCapture("sample.mp4")
# IF–ELSE to check if the video is opened successfully
    if not video.isOpened():
        raise ValueError("Error: Could not open video.")
    else:
        while video.isOpened():
            ret,frame = video.read()
            if not ret:
                break
        # Resize the frame
            frame = cv2.resize(frame, (500, 300))
        # Display the frame
            cv2.imshow("Output", frame)
        # Exit when 'q' is pressed
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
except ValueError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
#close the window
finally:
    video.release()
    cv2.destroyAllWindows()
