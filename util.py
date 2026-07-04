import numpy as np
import cv2

def get_limits(color):

    c = np.uint8([[color]]) #Here insert the bgr values you want to convert to hsv. uint8 means Unsigned 8-bit integer (0-255), opencv expects an image even if its one pixel, so we create 1x1 image
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)   #converting single pixel to HSV values.

    lowerLimit = hsvC[0][0][0] - 10, 100, 100   #increasing range because of shadows, lighting, etc.
    upperLimit = hsvC[0][0][0] + 10, 255, 255

    lowerLimit = np.array(lowerLimit, dtype=np.uint8)
    upperLimit = np.array(upperLimit, dtype=np.uint8)

    return lowerLimit, upperLimit