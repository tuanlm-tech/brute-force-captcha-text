import random
import string

# số dòng trong file (bao nhiêu password mẫu)
n = 100

# độ dài mỗi chuỗi password
length = 10  

with open("rockyou.txt", "w") as f:
    for _ in range(n):
        pwd = ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))
        f.write(pwd + "\n")

print("✅ File rockyou.txt đã tạo xong với", n, "chuỗi ngẫu nhiên.")
