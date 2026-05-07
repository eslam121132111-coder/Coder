#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import cv2
import numpy as np

def midpoint_filter(image, kernel_size=3):
    """
    Applies a midpoint filter to an image.
    
    :param image: Input grayscale image (NumPy array)
    :param kernel_size: The size of the square window (must be odd)
    :return: Filtered image
    """
    # 1. Find the local maximum in the window
    # We use a square structuring element for the neighborhood
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    
    max_img = cv2.dilate(image, kernel)
    
    # 2. Find the local minimum in the window
    min_img = cv2.erode(image, kernel)
    
    # 3. Calculate the midpoint: (max + min) / 2
    # Note: Convert to float to avoid overflow during addition, 
    # then back to uint8 for image display.
    midpoint = (max_img.astype(np.float32) + min_img.astype(np.float32)) / 2
    
    return midpoint.astype(np.uint8)

# --- Usage Example ---
# Load image in grayscale
img = cv2.imread("D:\GamalPhoto.jpeg", cv2.IMREAD_GRAYSCALE)

if img is not None:
    # Apply filter with a 3x3 window
    filtered_img = midpoint_filter(img, kernel_size=3)
    
    # Display results
    cv2.imshow('Original', img)
    cv2.imshow('Midpoint Filtered', filtered_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not found.")

