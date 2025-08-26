import cv2
import numpy as np
import pytesseract

# Đọc ảnh và phóng to nếu cần
img = cv2.imread('a84622f7-c35a-4505-8fab-0fe25b8aaf13.png')
img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

# Tạo mask theo màu (ví dụ dùng HSV hoặc trực tiếp BGR)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
lower = np.array([0, 0, 0]);   upper = np.array([100, 175, 110])
mask = cv2.inRange(hsv, lower, upper)
mask_inv = 255 - mask

# Inpaint để xóa đường kẻ
clean = cv2.inpaint(img, mask_inv, 3, cv2.INPAINT_TELEA)

# Chuyển sang xám và ngưỡng ảnh
gray = cv2.cvtColor(clean, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# Áp dụng morphology để làm nét ký tự
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3,3))
clean_thresh = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel, iterations=1)

# OCR với Tesseract
config = "--psm 7 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
text = pytesseract.image_to_string(clean_thresh, config=config)
print("Kết quả OCR:", text)
