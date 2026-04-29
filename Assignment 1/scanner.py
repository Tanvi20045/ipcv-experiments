#!/usr/bin/env python3
"""
Mini Project Assignment 1: Smart Document Scanner & Quality Analysis System

Student Name: TANVI BASIST
Roll No: 2301010166
Course: Image Processing & Computer Vision
"""

import os
import sys
import argparse
import numpy as np
import cv2
import matplotlib.pyplot as plt

# ------------------ UTILITY FUNCTIONS ------------------

def load_image(path):
    return cv2.imread(path)

def save_image(img, path):
    cv2.imwrite(path, img)

def convert_to_grayscale(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

def resize_image(img, size):
    return cv2.resize(img, size)

def downsample_image(img, factor):
    return img[::factor, ::factor]

def upsample_image(img, size):
    return cv2.resize(img, size)

def quantize_image(img, levels):
    step = 256 // levels
    return (img // step) * step

def display_images(images, titles, figsize=(10,5)):
    fig = plt.figure(figsize=figsize)
    for i in range(len(images)):
        plt.subplot(1, len(images), i+1)
        plt.imshow(images[i], cmap='gray')
        plt.title(titles[i])
        plt.axis('off')
    plt.show()
    return fig

def print_section_header(title):
    print("\n" + "="*60)
    print(title)
    print("="*60)

def compute_mse(img1, img2):
    return np.mean((img1 - img2) ** 2)

def compute_psnr(img1, img2):
    mse = compute_mse(img1, img2)
    if mse == 0:
        return float('inf')
    return 20 * np.log10(255.0 / np.sqrt(mse))

# ------------------ TASKS ------------------

def task_1():
    print_section_header("Task 1: Introduction")
    print("Smart Document Scanner System")
    print("Analyzing Sampling & Quantization Effects")

def task_2(image_path):
    print_section_header("Task 2: Image Acquisition")

    img = load_image(image_path)

    if img is None:
        print("❌ Error: Image not found. Check path.")
        sys.exit(1)

    img = resize_image(img, (512, 512))
    gray = convert_to_grayscale(img)

    display_images([img, gray], ["Original", "Grayscale"])

    return gray

def task_3(gray, output_dir):
    print_section_header("Task 3: Sampling")

    resolutions = [512, 256, 128]

    for r in resolutions:
        factor = 512 // r
        down = downsample_image(gray, factor)
        up = upsample_image(down, (512, 512))

        mse = compute_mse(gray, up)
        psnr = compute_psnr(gray, up)

        print(f"{r}x{r} → MSE: {mse:.2f}, PSNR: {psnr:.2f}")

        save_image(up, os.path.join(output_dir, f"sampling_{r}.jpg"))

def task_4(gray, output_dir):
    print_section_header("Task 4: Quantization")

    levels = [256, 16, 4, 2]

    for l in levels:
        q = quantize_image(gray, l)

        mse = compute_mse(gray, q)
        psnr = compute_psnr(gray, q)

        print(f"{l} levels → MSE: {mse:.2f}, PSNR: {psnr:.2f}")

        save_image(q, os.path.join(output_dir, f"quant_{l}.jpg"))

def task_5():
    print_section_header("Task 5: Conclusion")

    print("✔ Higher resolution = better quality")
    print("✔ Higher bit-depth = better detail")
    print("✔ Recommended: 512x512 & 8-bit")

# ------------------ MAIN ------------------

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', '-i', required=True, help="Image path")
    parser.add_argument('--output', '-o', default='outputs', help="Output folder")

    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    task_1()
    gray = task_2(args.input)
    task_3(gray, args.output)
    task_4(gray, args.output)
    task_5()

    print("\n✅ Done! Check output folder.")

if __name__ == "__main__":
    main()
    print("Running program...")
    input("Press Enter to exit...")