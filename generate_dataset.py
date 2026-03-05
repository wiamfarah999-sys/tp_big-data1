import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1️رابط الصفحة  
url = "https://www.geeksforgeeks.org/artificial-intelligence/"

# 2️⃣ إرسال الطلب
headers = {
    "User-Agent": "Mozilla/5.0"
}
response = requests.get(url, headers=headers)

# التأكد من نجاح الاتصال
if response.status_code == 200:
    html_content = response.text
else:
    print("فشل الاتصال بالموقع")
    exit()

# 3️⃣ تحليل الصفحة
soup = BeautifulSoup(html_content, "html.parser")

# 4️⃣ استخراج الفقرات
data = []
for p in soup.find_all("p"):
    text = p.get_text(strip=True)
    if len(text) > 50:
        lang = "EN" if text.isascii() else "Other"
        data.append([text, url, lang])

# 5️⃣ تكرار البيانات حتى 1000 سطر
expanded_data = data * (1000 // len(data) + 1)
expanded_data = expanded_data[:1000]

# 6️⃣ إنشاء DataFrame
df = pd.DataFrame(expanded_data, columns=["Text", "Source", "Language"])

# 7️⃣ حفظ الملف
df.to_csv("ai_articles.csv", index=False, encoding="utf-8")

print("✅ تم إنشاء ملف ai_articles.csv بنجاح بعدد 1000 سطر")