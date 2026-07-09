import requests

def run(target):
    # هام جداً: ضع مفتاحك هنا بين علامات التنصيص
    API_KEY = "ضـع_المفتـاح_الخـاص_بـك_هـنا" 
    
    # تحويل الرابط (لو دخلت google.com سيحدث خطأ، استخدم IP)
    results = f"--- SHODAN INTEL FOR: {target} ---\n"
    url = f"https://api.shodan.io/shodan/host/{target}?key={API_KEY}"
    
    try:
        response = requests.get(url, timeout=5)
        
        # تحقق من حالة الرد
        if response.status_code == 200:
            data = response.json()
            results += f"[+] Organization: {data.get('org', 'N/A')}\n"
            results += f"[+] Country: {data.get('country_name', 'N/A')}\n"
            results += f"[+] Open Ports: {str(data.get('ports', 'N/A'))}\n"
        elif response.status_code == 401:
            results += "[-] Error: Invalid API Key (Unauthorized).\n"
        else:
            results += f"[-] Error: Server returned status {response.status_code}\n"
            
    except Exception as e:
        results += f"[-] Connection Error: {e}\n"
            
    return results
