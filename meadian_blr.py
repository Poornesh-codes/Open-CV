import cv2
# IF–ELSE to check loading
try:
    img = cv2.imread("image.jpg")# Read the image
    if img is None:
        raise FileNotFoundError("Error: Image not found or cannot be loaded.")
    else:
        # Resize the image
        resize = cv2.resize(img, (600, 600))

        # Apply Median Blur
        kernel=3
        blur = cv2.medianBlur(resize, kernel)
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