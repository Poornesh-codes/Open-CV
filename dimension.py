import cv2  # Import the OpenCV library

# Error handling: check whether image is loaded
try:
    img = cv2.imread("image.jpg",0)
    if img is None:
        raise FileNotFoundError("Error: Image not found or cannot be loaded.")
    cv2.imshow("Thunder Breathing", img)
# Print the dimensions of the image
    print("Dimension of the image:", img.shape)
    cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    cv2.destroyAllWindows()