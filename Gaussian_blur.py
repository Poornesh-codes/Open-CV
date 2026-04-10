import cv2

# Read the image

try:
    img = cv2.imread("image.jpg")
    # IF–ELSE to check loading
    if img is None:
        raise FileNotFoundError("Error: Image not found or cannot be loaded.")
    else:
        # Resize the image
        resize = cv2.resize(img, (600, 600))
        # Apply Gaussian Blur
        ksize = (7, 7)
        sigmax= 0
        sigmay = 0
        blur = cv2.GaussianBlur(resize, ksize, sigmax)
        # Show images
        cv2.imshow("input", resize)
        cv2.imshow("output", blur)
        cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    cv2.destroyAllWindows()