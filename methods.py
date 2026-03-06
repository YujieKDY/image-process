import cv2 
import numpy as np
from enum import Enum

class WashMethod(Enum):
    TOZERO = 0
    TOZERO_INV = 1

def color2gray(img, threshold=10, maxval=255, wash_method=WashMethod.TOZERO):
    row = img.shape[0]
    col = img.shape[1]
    gray = np.zeros((row, col), np.uint8)
    for i in range(row):
        for j in range(col):

            r, g, b = img[i, j]

            match wash_method:
                case WashMethod.TOZERO:
                    if np.array([r, g, b]).var() > threshold:
                        gray[i, j] = 0

                case WashMethod.TOZERO_INV:
                    if np.array([r, g, b]).var() > threshold:                 
                        gray[i, j] = maxval
                        
    return gray