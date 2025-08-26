import cv2
import numpy as np
import pytesseract
import os

def preprocess_image(path):
    img = cv2.imread(path)
    if img is None:
        return None
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Adaptive thresholding
    thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY, 11, 2)
    # Remove horizontal lines
    kernel_h = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 1))
    lines_h = cv2.morphologyEx(255-thresh, cv2.MORPH_OPEN, kernel_h, iterations=1)
    clean_h = cv2.subtract(255-thresh, lines_h)
    # Remove vertical lines
    kernel_v = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 25))
    lines_v = cv2.morphologyEx(255-thresh, cv2.MORPH_OPEN, kernel_v, iterations=1)
    clean_v = cv2.subtract(clean_h, lines_v)
    # Invert back (black text, white bg)
    result = cv2.bitwise_not(clean_v)
    # Denoise and sharpen
    result = cv2.medianBlur(result, 3)
    result = cv2.GaussianBlur(result, (3,3), 0)
    # Resize for better OCR
    result = cv2.resize(result, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    # Add white border for OCR
    result = cv2.copyMakeBorder(result, 10, 10, 10, 10, cv2.BORDER_CONSTANT, value=(255,255,255))
    return result

def recognize_captcha(img):
    if img is None:
        return "[Image not found or unreadable]"
    configs = [
        "--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789",
        "--psm 8 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789",
        "--psm 6 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    ]
    results = [pytesseract.image_to_string(img, config=c).strip() for c in configs]
    # Pick the longest non-empty result
    results = [r for r in results if r]
    return max(results, key=len) if results else ""

def main():
    for fname in os.listdir('.'):
        if fname.lower().endswith('.png'):
            img = preprocess_image(fname)
            result = recognize_captcha(img)
            print(f"{fname}: {result}")

if __name__ == "__main__":
    main()
