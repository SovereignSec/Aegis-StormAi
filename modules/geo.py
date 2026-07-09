import requests

def run(target):
    # نستخدم خدمة ip-api المجانية
    try:
        url = f"http://ip-api.com/json/{target}"
        response = requests.get(url).json()
        
        if response['status'] == 'success':
            return f"Country: {response['country']}\nCity: {response['city']}\nISP: {response['isp']}"
        else:
            return "Could not find geolocation for this target."
    except Exception as e:
        return f"Error: {str(e)}"
