import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread('flower.png', cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Image not found")
    exit()

def sampling(img, factor):
    return img[::factor, ::factor]

def quantization(img, levels):
    step = 256 // levels
    return (img // step) * step

sampling_factors = [1, 2, 4]
quant_levels = [256, 64, 16]

# Sampling
plt.figure(figsize=(10, 4))
for i, f in enumerate(sampling_factors):
    plt.subplot(1, 3, i+1)
    plt.imshow(sampling(image, f), cmap='gray')
    plt.title(f'Sampling = {f}')
    plt.axis('off')
plt.show()

# Quantization
plt.figure(figsize=(10, 4))
for i, q in enumerate(quant_levels):
    plt.subplot(1, 3, i+1)
    plt.imshow(quantization(image, q), cmap='gray')
    plt.title(f'Levels = {q}')
    plt.axis('off')
plt.show()