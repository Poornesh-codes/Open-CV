import cv2
#reads img 
img = cv2.imread("image.jpg", cv2.IMREAD_COLOR)
# error handling for image loading
    if img is None:
        print("error:img not found !")
    # Resize the image
    resize =cv2.resize(img,(600,600))
    # Bilateral filter parameters
    sigma_colour=170
    sigma_space= 150
    d = 9 #(pixel nieghborhood diameter)
#bilateralfilter
    filter= cv2.bilateralFilter(resize,d,sigma_color=sigma_colour, sigma_space=sigma_space)
    #just to get output
    cv2.imshow("input",resize)
    cv2.imshow("output",filter)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
