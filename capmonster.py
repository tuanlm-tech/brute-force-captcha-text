import asyncio
from capmonstercloudclient import CapMonsterClient, ClientOptions
from capmonstercloudclient.requests import ImageToTextRequest

API_KEY = "0cfb01d1554bc65fcfc6c9df90e08d45"

# phải tạo options trước
options = ClientOptions(api_key=API_KEY)
client = CapMonsterClient(options=options)

with open("caption.png", "rb") as f:
    image_data = f.read()

task = ImageToTextRequest(image_bytes=image_data)

async def solve_captcha():
    return await client.solve_captcha(task)

solution = asyncio.run(solve_captcha())
print("Kết quả CAPTCHA:", solution.text)
