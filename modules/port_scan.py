import socket

def run(target):
    # المنافذ الأكثر شهرة التي نريد فحصها
    ports = [21, 22, 23, 25, 53, 80, 110, 443, 445, 8080]
    results = f"[*] Scanning ports for: {target}\n"

    for port in ports:
        # إنشاء اتصال
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)

        # محاولة الاتصال بالمنفذ
        result = s.connect_ex((target, port))
        if result == 0:
            results += f"[+] Port {port}: OPEN\n"
        s.close()

    if len(results.split('\n')) == 2: # إذا لم يفتح أي منفذ
        return "No open ports found."
    return results
