# how to Run?
# first pip install opencv-python
1. Install dependency: pip install opencv-python
2. Place the image in the project folder -rename it image.jpg
3. add ur video file in the folder rename it as sample.mp4
import cv2 is the library OpenCV
4. to run a program open terminal and run - "python filename.py"
### Error handling
* if else - for img,file not found error
* try-except block to handle unexpected crashes 

Reading a image----

cv2.imread("path") to read the image which are in the format png,jpg,jpeg...

we can change the mode of the image by passing 0,-1,1...as second argument

im using if else condition for error handling..

cv2.waitKey(0) to wait the image till closed
cv2.destroyAllWindows() to close it properly
Writing--(saving the file)

The processed image can be saved using cv2.imwrite().

this saves the image in the same folder 
img.shape gives the dimension of the image

using cv2.resize(img, (width, height)) this we can resize an image

# Extract width and height from img.shape
* height = img.shape[0]  # number of rows
* width = img.shape[1]   # number of columns, the original (width,height)
# Morphological operations on image
Create a 5×5 structuring element
Perform erosion ,output-(erosion.png)
Perform dilation, output-(Dilation.png)
using dtype uint8 , is a data type that can hold values from 0 to 255
## opening ,closing ,gradiant , blackhat,tophat operations 
for opening cv2.morphologyEx(resized_img, cv2.MORPH_OPEN, kernel) 

for closing cv2.morphologyEx(resized_img, cv2.MORPH_CLOSE, kernel) 

for gradiant cv2.morphologyEx(resized_img, cv2.MORPH_GRADIENT, kernel) 

for blackhat cv2.morphologyEx(resized_img, cv2.MORPH_BLACKHAT, kernel) 

for tophat cv2.morphologyEx(resized_img, cv2.MORPH_TOPHAT, kernel) 

Gradient: Shows the boundaries of objects by difference of dilation and erosion.
Top‑hat: Highlights bright regions 
Black‑hat: Highlights dark regions 

# fliping an image
* for vertical
   * cv2.flip(img,0)
* for horizontal flip
  * cv2.flip(img,1)
* for fliping both way 
  * cv2.flip(img,-1)

size of image in bytes :\
img.size : returns the size of img in bytes
# resizing an image with aspect ratio 
resizing the image with maintaining its aspect ratio..
cv2.resize(img,dim,interpolation)
where interpolation=cv2.INTER_AREA and dim =(width,height)
* scale = 50  
    * Calculate new width and height
    * width = int(img.shape[1] * scale / 100)
    * height = int(img.shape[0] * scale / 100) 

scaling up -> Zooming in
scaling down -> Shrinking out
we can using interpolation based on aspect ratio 
interpolation cubic is INTER_CUBIC
interpolation linear is INTER_LINEAR 
interpolation area is INTER_AREA
interpolation nearest is INTER_NEAREST
in aspect_ration.png the dimensions are :
Dimensions of the Original image: (736, 1308, 3) \
Dimensions of the Resized image: (368, 654, 3)

# adding shapes and text
line : Used cv2.line() to draw line
Circle: Used cv2.circle() to draw a circular shape by specifying the center point, radius, color, and thickness.
Rectangle: Used cv2.rectangle() to draw a rectangle by giving the top‑left and bottom‑right coordinates.
Polygon: Created an array of points (pts_poly) and used cv2.polylines() to draw a closed polygon shape.
PutText: Added text on the image using cv2.putText() with custom font, size, color, and thickness.
img = np.zeros((600,800, 3), dtype=np.uint8) for black background
img.fill(255) for filling background white 
![add shapes](./screenshot/adding_shapes.png)
![shape font](./screenshot/Shape_font.png)
# shifting
 using cv2.warpAffine(), which applies the translation matrix (s) to the original image
![shifting image](./screenshot/shifting.png)
# rotating a image
rotates the image by (angle) degrees around its center using OpenCV’s getRotationMatrix2D() to generate a  rotation matrix.
![rotatiing image](./screenshot/rotate_img_90.png)
# Thresholding
applies binary thresholding to a image using OpenCV’s cv2.threshold() function. Pixels with intensity greater than the threshold value (200) are set to white (255), and the rest are set to black.
Using threshold helps to find the object much easier .
# guassian blur
Used GuassianBlur() , here ksize is positive and odd integer \
output screenshot- Guassian_blr.png 
![gaussian blur](./screenshot/Gaussian_blr.png)
## meadian blur
![meadian blur](./screenshot/Meadian_blr.png)
## bilataral filter
![bilateral filter](./screenshot/bilateral_filter.png)
# edge detection
![canny edge](./screenshot/edge_detection.png)

This program performs edge detection by first applying noise reduction, then calculating the gradient intensity of the image to identify strong edge regions. It uses non‑maximum suppression to thin the edges and applies thresholding

# reading a video
Reads and displays a video frame‑by‑frame, resizing each frame and stopping when ‘q’ is pressed.\
![reading video](./screenshot/reading_video.png)
# writing a video
reads the frame by frame of video saves it in the new mp4, till loop runs, stops when 's'(desired key) pressed  , u can see output.mp4 is created in the same folder 

# accessing to webcam

This program opens the system webcam and displays live video frames continuously using OpenCV. The video feed stops and the window closes when the user presses the ‘p’ key.
![webcam](./screenshot/webcam.png)




