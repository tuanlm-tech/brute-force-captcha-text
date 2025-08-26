import cv2
import pytesseract

# Đọc ảnh
img = cv2.imread("clean8.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Giảm nhiễu + tăng độ nét
gray = cv2.medianBlur(gray, 3)
gray = cv2.GaussianBlur(gray, (3,3), 0)

# Nhị phân hóa
_, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# Morphology để xóa chấm nhiễu
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2,2))
clean = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)

# OCR
text = pytesseract.image_to_string(
    clean,
    config="--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
)

print("Kết quả CAPTCHA:", text.strip())
