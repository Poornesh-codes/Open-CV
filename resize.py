import cv2  
img = cv2.imread("image.jpg", 0)
# Error handling:
try:
    if img is None:
        raise FileNotFoundError("Error: Image not found or unable to load.")
    # Print the dimensions of the image
    print("Dimension of the image:", img.shape)
    height = 400
    width =400
    # Resize the image (using same dimensions)
    resized = cv2.resize(img, (width, height))
    # Display the resized image
    cv2.imshow("thunder breathing", resized)
    cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    cv2.destroyAllWindows()