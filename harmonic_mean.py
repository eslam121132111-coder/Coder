#!/usr/bin/env python
# coding: utf-8

# In[1]:


import cv2
import numpy as np

def harmonic_mean_filter(image, kernel_size=3):
    # Convert image to float to prevent overflow/precision issues
    img_float = image.astype(np.float64)
    
    # Define the formula: 1 / pixel_value
    # We add a tiny epsilon to avoid division by zero
    epsilon = 1e-8
    reciprocal_img = 1.0 / (img_float + epsilon)
    
    # Sum the reciprocals within the local window (kernel)
    kernel = np.ones((kernel_size, kernel_size), np.float64)
    sum_reciprocal = cv2.filter2D(reciprocal_img, -1, kernel)
    
    # Final formula: (m * n) / sum(1 / pixels)
    num_pixels = kernel_size * kernel_size
    output = num_pixels / sum_reciprocal
    
    # Convert back to uint8
    return np.uint8(np.clip(output, 0, 255))

# Usage
img = cv2.imread("D:\GamalPhoto.jpeg")
#print(img)
#cv2.imshow(img)
# Read as grayscale
filtered_img = harmonic_mean_filter(img, kernel_size=3)

cv2.imshow('Original', img)
cv2.imshow('Harmonic Mean Filter', filtered_img)
cv2.waitKey(0)
cv2.destroyAllWindows()


# In[ ]:





# In[ ]:




