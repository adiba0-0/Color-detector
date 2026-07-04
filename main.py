import cv2  #WE IMPORTED OPENCV'S LIBRARY, cv2 is the library name, containing all the various participants like cameras, videos, etc (as tools)
from PIL import Image #Python Imaging Library (PIL), only imported Image tool.
from util import get_limits


yellow = [0, 255, 255] #YELLOW IN BGR (OPENCV DEFAULT COLOR FORMAT IS BGR) COLOR SPACE
cap = cv2.VideoCapture(0) #VideoCapture is the OpenCV function for opening camera and my laptop supports only VideoCapture(0), not 1 or 2 T^T OPEN CAMERA NUMBER 0

#cap is just a variable
#EVERY CAMERA HAS AN INDEX:
# BUILT-IN CAMERA= 0
# USB CAMERA=1
# EXTERNAL CAMERA=2

while True: #infinite loop condition, if we didn't use loop it will stop after taking one picture.
    ret, frame = cap.read()  #ret = True, frame= image. Frame is one picture from the video.

    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV) #converting original bgr color space to hsv (HSV- HUE, SATURATION, VALUE) frame is the webcam image

    lowerLimit, upperLimit = get_limits(color=yellow)  #returns two values

    mask = cv2.inRange(hsvImage, lowerLimit, upperLimit)  #For each pixel, opencv would check HSV value, if its between lower and upper limit, make pixel white, if NOT, make pixel black.

    mask_ = Image.fromarray(mask)  #Opencv stores images as numpy arrays, so we converted opencv image to pillow Image

    bbox = mask_.getbbox()   #Bounding Box, for seeing which area contains all the white pixels and finds it height, width, etc.

    if bbox is not None:
        x1, y1, x2, y2 = bbox    #if YES, create a rectangle around it. IF bbox contains (150, 60, 280, 200) ex. x1=150, y1=60, x2=280, y2=200.

        frame = cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 5)       #creates a rectangle around it (Image, starting point, ending point, green color rectangle, thickness 5)

        centerX = (x1 + x2)//2
        centerY = (y1 + y2)//2
        h, s, v = hsvImage[centerY, centerX]

        text = f"HSV: [{h}, {s}, {v}]"

        cv2.putText(frame, text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow('frame', frame) #imshow means image show. Creates a window for webcam 'frame' is title of the image, frame is the image to be displayed

    if cv2.waitKey(1) & 0xFF == ord('q'): #waitKey(1) means wait 1 millisecond for a keyboard key. If no key is pressed, -1. IF a key is pressed, it returns a number. Every keyboard key has a number, ord means return me the number of the specific letter ord('q') returns 113 cause q=113
        break    #stopping the loop DID USER PRESS Q? YES? EXIT.

cap.release()       #returning the camera, so other applications can also use it.

cv2.destroyAllWindows()         #WHEN WE'RE DONE the window of webcam is destroyed.