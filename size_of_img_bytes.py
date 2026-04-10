import cv2
try:
    img = cv2.imread("image.jpg")
    # If image not found 
    if img is None:
        raise FileNotFoundError("Error: Image not found or cannot be loaded.")
    else:
        width = 500
        height = 500
        resized = cv2.resize(img, (width, height))

    # Display the resized image
        cv2.imshow("original", resized)

        # Print size of image in bytes (rows * cols)
        print("The size of image in bytes is:", img.size)

        cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    cv2.destroyAllWindows()