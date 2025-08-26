import cv2
import pytesseract
import numpy as np

# Đọc ảnh
img = cv2.imread("caption.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Nhị phân + đảo màu
_, thresh = cv2.threshold(gray, 0, 255,
                          cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

# Xóa nhiễu nhỏ
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2,2))
clean = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)

# Đảo lại: chữ đen nền trắng
clean = cv2.bitwise_not(clean)

# OCR bằng Tesseract
text = pytesseract.image_to_string(
    clean,
    config="--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
)

print("Kết quả CAPTCHA:", text.strip())

# Hiển thị ảnh
cv2.imshow("Original", img)
cv2.imshow("Processed", clean)
cv2.waitKey(0)
