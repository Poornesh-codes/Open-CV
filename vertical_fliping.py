import cv2
try:
    img = cv2.imread("image.jpg")
    # Check if image found
    if img is None:
        raise FileNotFoundError("Error: Image not found or cannot be loaded.")

    width = 500
    height = 500
    resized = cv2.resize(img, (width, height))
    # Perform flips
    flip_vertical = cv2.flip(resized, 0)      # Flip top-bottom

    # Display results
    cv2.imshow("Original", resized)
    cv2.imshow("Vertical Flip (0)", flip_vertical)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

except FileNotFoundError as e:
    print(e)

except Exception as e:
    print("An unexpected error occurred:", e)