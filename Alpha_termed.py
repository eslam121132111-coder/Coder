#!/usr/bin/env python
# coding: utf-8

# In[1]:


import cv2
import numpy as np

def alpha_trimmed_mean_filter(image, kernel_size=3, d=2):
    """
    Applies an alpha-trimmed mean filter to an image.
    
    :param image: Input grayscale image
    :param kernel_size: Size of the square neighborhood (e.g., 3 for 3x3)
    :param d: Number of pixels to trim (total from both ends)
    :return: Filtered image
    """
    if d >= kernel_size**2:
        raise ValueError("d must be less than the total number of pixels in the window.")
    
    # Pad the image to handle borders
    padding = kernel_size // 2
    padded_img = cv2.copyMakeBorder(image, padding, padding, padding, padding, cv2.BORDER_REPLICATE)
    
    output = np.zeros_like(image)
    rows, cols = image.shape

    for i in range(rows):
        for j in range(cols):
            # Extract the window
            window = padded_img[i:i+kernel_size, j:j+kernel_size].flatten()
            
            # Sort the pixels in the window
            sorted_window = np.sort(window)
            
            # Trim 'd/2' from the start and 'd/2' from the end
            # Using d//2 to ensure we take equal amounts from both sides
            trim_count = d // 2
            trimmed_window = sorted_window[trim_count : len(sorted_window) - trim_count]
            
            # Calculate the mean of the remaining pixels
            output[i, j] = np.mean(trimmed_window)
            
    return output.astype(np.uint8)

# --- Example Usage ---
img = cv2.imread('Img_02_13.jpg', 0)
filtered = alpha_trimmed_mean_filter(img, kernel_size=3, d=2)
cv2.imshow('original',img)
cv2.imshow('Result', filtered)
cv2.waitKey(0)
cv2.distroywindows()
cv
