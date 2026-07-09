import requests

def run(target):
    # قائمة بأسماء النطاقات الفرعية الأكثر شيوعاً
    subdomains = ["www", "mail", "dev", "admin", "test", "ftp", "cpanel", "blog"]
    found = []
    
    print(f"[*] Starting Subdomain Scan on: {target}")
    
    for sub in subdomains:
        url = f"http://{sub}.{target}"
        try:
            # نحاول الاتصال بالموقع
            response = requests.get(url, timeout=2)
            if response.status_code == 200:
                found.append(url)
        except:
            continue
            
    if found:
        return "\n".join(found)
    else:
        return "No subdomains found."
