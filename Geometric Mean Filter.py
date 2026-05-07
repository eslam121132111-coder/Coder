import cv2
import numpy as np

def geometric_mean_filter(image, kernel_size=3):
    # Padding the image to handle borders
    pad_size = kernel_size // 2
    padded_image = np.pad(image, pad_size, mode='reflect')
    
    # Output image
    filtered_image = np.zeros_like(image, dtype=np.float64)

    for i in range(image.shape[0]):
        for j in range(image.shape[1]):
            # Extract local region
            local_region = padded_image[i:i+kernel_size, j:j+kernel_size]
            
            # Compute geometric mean
            product = np.prod(local_region.astype(np.float64) + 1e-8)  # avoid log(0)
            n = kernel_size * kernel_size
            g_mean = product ** (1.0 / n)
            
            filtered_image[i, j] = g_mean

    # Normalize and convert back to uint8
    filtered_image = np.clip(filtered_image, 0, 255)
    return filtered_image.astype(np.uint8)

# Example usage
if __name__ == "__main__":
    # Load image in grayscale
    image_path = 'D:/courses_2024_2025/SecondTerm/Udergraduate/ImageProcessing/lab_image/Img_02_13.jpg'
    #image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    if image is None:
        print("Failed to load image.")
    else:
        filtered = geometric_mean_filter(image, kernel_size=3)

        # Display results
        cv2.imshow("Original", image)
        cv2.imshow("Geometric Mean Filtered", filtered)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
