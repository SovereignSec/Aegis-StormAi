import requests
import time

# الرابط الخاص بك
webhook_url = "https://discord.com/api/webhooks/1524484440313561119/nYHuX5hPoNr-30bSZfW8DNB7DB7_1bL6AfiQXhuum4Dm80T-mNGt8N02deMvjj7eBYA-"

# الرسالة التي سيتم إرسالها
data = {
    "content": "🐺 السكربت يعمل الآن وأنا نائم! 🔥"
}

def send_message():
    try:
        response = requests.post(webhook_url, json=data)
        if response.status_code == 204:
            print("✅ تم إرسال الرسالة بنجاح!")
        else:
            print(f"❌ فشل الإرسال، كود الخطأ: {response.status_code}")
    except Exception as e:
        print(f"⚠️ حدث خطأ: {e}")

print("🚀 السكربت بدأ العمل في الخلفية...")

# حلقة تكرار لإرسال الرسالة كل ساعة (3600 ثانية)
while True:
    send_message()
    time.sleep(3600)
