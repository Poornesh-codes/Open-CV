import cv2
try:
    
    video = cv2.VideoCapture("sample.mp4")  
    if not video.isOpened():
        raise FileNotFoundError("Error: Video not found or cannot be loaded.")
    #to get the exact fps of video: using the video.get() with cv2.CAP_PROP_FPS
    fps    = video.get(cv2.CAP_PROP_FPS)
    width  = 3840
    height = 2160

    fourcc = cv2.VideoWriter_fourcc(*'mp4v') #to compress the video and save it in mp4 format
    output = cv2.VideoWriter("output.mp4", fourcc, fps, (width, height))

    while video.isOpened(): # while will run until the video is opened
        ret, frame = video.read()
        if ret:
            output.write(frame)
            cv2.imshow("Frame", frame)
            #when 's' is pressed, the loop will break and the video will save till that frame.
            if cv2.waitKey(10) == ord("s"):
                break
        else:
            break
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    cv2.destroyAllWindows()
    
