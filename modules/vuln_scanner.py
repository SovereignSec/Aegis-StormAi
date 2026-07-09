import requests

def run(target):
    # تحويل الرابط إذا لم يحتوي على http
    if not target.startswith("http"):
        target = "http://" + target
    
    # قائمة المسارات الحساسة للبحث عنها
    paths = [
        "/robots.txt",
        "/.env",
        "/.git/config",
        "/config.php",
        "/admin",
        "/backup"
    ]
    
    results = f"--- VULNERABILITY SCAN FOR: {target} ---\n"
    
    for path in paths:
        url = target + path
        try:
            response = requests.get(url, timeout=3)
            if response.status_code == 200:
                results += f"[!] FOUND SENSITIVE PATH: {url} (Status: 200 OK)\n"
            else:
                results += f"[-] {url} (Status: {response.status_code})\n"
        except:
            results += f"[-] Could not connect to {url}\n"
            
    return results
