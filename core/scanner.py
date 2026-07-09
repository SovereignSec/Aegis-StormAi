import socket

def scan_ports(target):
    # قائمة بأهم المنافذ التي نبحث عنها
    common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 8080]
    results = []
    
    print(f"[*] Starting Port Scan on: {target}")
    
    for port in common_ports:
        # إنشاء اتصال TCP
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5) # سرعة الفحص
        
        result = s.connect_ex((target, port))
        if result == 0:
            results.append(f"Port {port}: OPEN")
        s.close()
    
    if not results:
        return "No open ports found."
    return "\n".join(results)
