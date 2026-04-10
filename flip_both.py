import cv2
try:
    img = cv2.imread("image.jpg")
    # Check if image found
    if img is None:
        raise FileNotFoundError("Error: Image not found")

    width = 500
    height = 500
    resized = cv2.resize(img, (width, height))
    # Perform flips
    flip_both = cv2.flip(resized, -1)         # Flip both ways

    # Display results
    cv2.imshow("Original", resized)
    cv2.imshow("Both Flip (-1)", flip_both)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

except FileNotFoundError as e:
    print(e)

except Exception as e:
    print("An unexpected error occurred:", e)