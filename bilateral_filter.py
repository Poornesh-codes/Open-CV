import cv2

# Read the image
img = cv2.imread("image.jpg", cv2.IMREAD_COLOR)

# error handling for image loading
try:

    if img is None:
        raise FileNotFoundError("Error: Image not found or cannot be loaded.")
    # Resize the image
    resize = cv2.resize(img, (600,600))
    # Bilateral filter parameters
    sigma_color = 170
    sigma_space = 150
    d = 9   # Diameter of pixel neighborhood

    # Apply bilateral filter
    blur = cv2.bilateralFilter(resize, d, sigma_color, sigma_space)

    # Display input and output
    cv2.imshow("input", resize)
    cv2.imshow("output", blur)
    cv2.waitKey(0)
except FileNotFoundError as e:
    print(e)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:    
    cv2.destroyAllWindows()