import datetime
import os

def log_action(target, module):
    # إنشاء مجلد للسجلات إذا لم يكن موجوداً
    if not os.path.exists("logs"):
        os.makedirs("logs")

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] ACTION: {module} | TARGET: {target}\n"

    # الكتابة في ملف السجل
    with open("logs/aegis_audit.log", "a") as f:
        f.write(log_entry)
