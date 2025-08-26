import cv2
import numpy as np
import sys
import pytesseract

# Đọc ảnh (truyền file ảnh khi chạy: python filter.py input.png output.png)
input_path = sys.argv[1]
output_path = sys.argv[2]

# Đọc ảnh gốc
captcha = cv2.imread(input_path)

# Chuyển sang grayscale
gray = cv2.cvtColor(captcha, cv2.COLOR_BGR2GRAY)

# Đảo màu: foreground trắng, background đen
inverted = cv2.bitwise_not(gray)

# Kernel nhỏ để lọc nhiễu
kernel = np.ones((2, 2), np.uint8)

# Opening = erosion + dilation (loại bỏ noise nhỏ)
clean = cv2.morphologyEx(inverted, cv2.MORPH_OPEN, kernel)

# Đảo màu lại (chữ đen, nền trắng)
clean = cv2.bitwise_not(clean)

# Thêm viền trắng để OCR dễ đọc hơn
clean = cv2.copyMakeBorder(clean, 10, 10, 10, 10,
                           cv2.BORDER_CONSTANT, value=(255, 255, 255))

# Lưu ảnh đã xử lý
cv2.imwrite(output_path, clean)

# --- OCR ---
# Chuyển sang grayscale để OCR tốt hơn
gray = cv2.cvtColor(clean, cv2.COLOR_BGR2GRAY)

# Giảm nhiễu
gray = cv2.medianBlur(gray, 3)
gray = cv2.GaussianBlur(gray, (3,3), 0)

# Nhị phân hóa
_, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# Morphology để xóa chấm nhiễu
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2,2))
final_img = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)

# OCR với whitelist ký tự
text = pytesseract.image_to_string(
    final_img,
    config="--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
)

print("Kết quả CAPTCHA:", text.strip())

# Hiển thị
cv2.imshow("Original", captcha)
cv2.imshow("Cleaned", clean)
cv2.imshow("Final for OCR", final_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
