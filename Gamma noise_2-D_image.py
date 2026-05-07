import numpy as np
import cv2
import matplotlib.pyplot as plt

def add_erlang_noise(image, k=2, scale=20):
    """
    Add Erlang (Gamma) noise to a 2D grayscale image.

    Parameters:
        image: 2D numpy array, input grayscale image
        k: integer, shape parameter of Erlang distribution (k >= 1)
        scale: float, scale parameter (theta) of the Gamma distribution

    Returns:
        noisy_image: 2D numpy array, image with Erlang noise added
    """
    if len(image.shape) != 2:
        raise ValueError("Only 2D grayscale images are supported.")

    # Normalize the image to [0, 1]
    image = image.astype(np.float32) / 255.0

    # Generate Erlang-distributed noise
    noise = np.random.gamma(shape=k, scale=scale / 255.0, size=image.shape)

    # Add noise to the image and clip to [0, 1]
    noisy_image = image + noise
    noisy_image = np.clip(noisy_image, 0, 1)

    # Scale back to [0, 255]
    noisy_image = (noisy_image * 255).astype(np.uint8)

    return noisy_image

# Load a grayscale image
image_path = 'D:/courses_2024_2025/SecondTerm/Udergraduate/ImageProcessing/lab_image/Img_02_13.jpg'
image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

if image is None:
    raise FileNotFoundError("Image not found. Please check the file path.")

# Apply Erlang noise
noisy_image = add_erlang_noise(image, k=3, scale=20)

# Show original and noisy image
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.title("Original Image")
plt.imshow(image, cmap='gray')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.title("Erlang Noise Image")
plt.imshow(noisy_image, cmap='gray')
plt.axis('off')

plt.tight_layout()
plt.show()
