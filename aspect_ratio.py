import cv2

try:   
    img = cv2.imread("image.jpg")
    if img is None:
        raise FileNotFoundError("Error: Image not found")
    print("Dimensions of the Original image:", img.shape)

    scale = 50  # percentage to reduce size
    # Calculate new width and height
    width = int(img.shape[1] * scale / 100)
    height = int(img.shape[0] * scale / 100)
    dim = (width, height)
    # Resize the image
    resized = cv2.resize(img, dim, interpolation=cv2.INTER_AREA)
    print("Dimensions of the Resized image:", resized.shape)
    # Display images
    cv2.imshow("original", img)
    cv2.imshow("resized", resized)
    cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    #need to close window after display,even inbetween some error occurs
    cv2.destroyAllWindows()