import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# Generate Gaussian noise samples
mean = 0
std_dev = 1
num_samples = 100000
noise_samples = np.random.normal(mean, std_dev, num_samples)

# Sort the samples for CDF
sorted_samples = np.sort(noise_samples)
cdf = np.arange(1, num_samples + 1) / num_samples

# Estimate PDF by numerical differentiation of CDF
pdf_estimate = np.gradient(cdf, sorted_samples)

# Plot the estimated CDF and PDF
plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.plot(sorted_samples, cdf, label='Estimated CDF', color='blue')
plt.title('Cumulative Distribution Function')
plt.xlabel('Value')
plt.ylabel('CDF')
plt.grid(True)
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(sorted_samples, pdf_estimate, label='Estimated PDF', color='red')
plt.title('Probability Density Function (via CDF derivative)')
plt.xlabel('Value')
plt.ylabel('PDF')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()
