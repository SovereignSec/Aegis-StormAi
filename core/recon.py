import socket

def run_recon(target):
    try:
        # جلب الـ IP الخاص بالدومين
        ip = socket.gethostbyname(target)
        result = f"Target: {target} | IP Address: {ip}"
        return result
    except Exception as e:
        return f"Error scanning {target}: {str(e)}"
