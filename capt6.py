import cv2
import numpy as np

def preprocess_captcha(path, save_path="clean.png"):
    img = cv2.imread(path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Nhị phân hóa
    _, thresh = cv2.threshold(gray, 0, 255,
                              cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # Kernel dài theo chiều ngang để bắt đường kẻ
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 1))
    lines = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)

    # Xóa đường kẻ ra khỏi ảnh nhị phân
    clean = cv2.subtract(thresh, lines)

    # Đảo màu lại (chữ đen, nền trắng)
    result = cv2.bitwise_not(clean)

    cv2.imwrite(save_path, result)
    return result

# Ví dụ xử lý một captcha
cleaned = preprocess_captcha("caption8.png")
cv2.imshow("Cleaned", cleaned)
cv2.waitKey(0)
