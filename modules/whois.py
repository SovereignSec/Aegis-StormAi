import whois

def run(target):
    try:
        w = whois.whois(target)
        return str(w)
    except Exception as e:
        return f"Error: {str(e)}"
