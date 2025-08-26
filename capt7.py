import cv2
import pytesseract
import os
import numpy as np

# Đường dẫn đến Tesseract nếu cần
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def preprocess_and_recognize_final(image_path):
    """
    Xử lý ảnh captcha nâng cao và nhận dạng văn bản.
    """
    if not os.path.exists(image_path):
        print(f"Lỗi: Không tìm thấy file ảnh {image_path}")
        return None

    image = cv2.imread(image_path)
    if image is None:
        return None

    # Chuyển đổi sang grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Làm mờ ảnh để giảm bớt nhiễu ban đầu
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Áp dụng ngưỡng thích ứng để xử lý độ sáng không đồng đều
    # Tùy chỉnh các tham số cho phù hợp với từng ảnh
    thresh = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
    
    # Đảo ngược màu để PyTesseract dễ nhận dạng (nền đen, chữ trắng)
    thresh = cv2.bitwise_not(thresh)

    # Loại bỏ nhiễu bằng phép toán 'mở' với kernel lớn hơn
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (4, 4))
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)

    # Cấu hình PyTesseract
    # Giới hạn chỉ nhận dạng chữ cái và số
    custom_config = r'--oem 3 --psm 6 -c tessedit_char_whitelist=abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'

    # Nhận dạng văn bản
    text = pytesseract.image_to_string(opening, config=custom_config)
    
    # Làm sạch chuỗi
    text = ''.join(char for char in text if char.isalnum())

    return text.strip()

if __name__ == "__main__":
    captcha_images = ['caption.png', 'caption8.png', 'caption7.png', 'caption2.png', 'caption6.png']

    for image_file in captcha_images:
        recognized_text = preprocess_and_recognize_final(image_file)
        if recognized_text is not None:
            print(f"Ảnh: {image_file} -> Chuỗi nhận dạng: '{recognized_text}'")