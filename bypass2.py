import os
import requests
import random
import string
import re
import time

# -----------------------------
# 1. Thiết lập thư mục lưu ảnh
# -----------------------------
save_folder = "captcha_images"
os.makedirs(save_folder, exist_ok=True)  # tạo folder nếu chưa có

# -----------------------------
# 2. Sinh UUID ngẫu nhiên
# -----------------------------
chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-={}[]|:;<>,.?/~"
num_uuids = 9999
uuid_set = set()  # dùng set để tránh trùng lặp

while len(uuid_set) < num_uuids:
    length = random.randint(1, 50)  # độ dài ngẫu nhiên 1-50
    uuid = ''.join(random.choices(chars, k=length))
    uuid_set.add(uuid)

# Chuyển set thành list
uuid_list = list(uuid_set)
print(f"Tổng số UUID đã tạo: {len(uuid_list)}")
print("Một số UUID ví dụ:", uuid_list[:10])

# -----------------------------
# 3. Tải ảnh CAPTCHA từ server
# -----------------------------
url_template = "https://rootca.mk.com.vn:28091/captcha?uuid={uuid}"

for idx, uuid in enumerate(uuid_list, 1):
    # Sanitize tên file (loại bỏ ký tự không hợp lệ)
    safe_uuid = re.sub(r'[\\/*?:"<>|]', "_", uuid)
    file_path = os.path.join(save_folder, f"{safe_uuid}.png")

    # Tạo URL request
    url = url_template.format(uuid=uuid)
    try:
        response = requests.get(url, timeout=5)  # timeout 5 giây
        if response.status_code == 200:
            with open(file_path, "wb") as f:
                f.write(response.content)
            print(f"[{idx}/{num_uuids}] Download thành công: {file_path}")
        else:
            print(f"[{idx}/{num_uuids}] Lỗi khi download UUID: {uuid}, Status: {response.status_code}")
    except Exception as e:
        print(f"[{idx}/{num_uuids}] Lỗi khi request UUID: {uuid}, Error: {e}")

    # # Delay 0.1 giây tránh quá tải server
    # time.sleep(0.1)

print("Hoàn tất download tất cả CAPTCHA!")
