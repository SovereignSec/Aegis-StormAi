from colorama import Fore, Style

def show_banner():
    banner = f"""
{Fore.CYAN}
   ___       _         ___  _                  
  / _ \     (_)       / __|| |_   ___   _ _  _ 
 / _/ |    | |      \__ \|  _| / _ \ | '_|| |
/_/ \_\   _| |      |___/ \__| \___/ |_|  |_|
       |__/ 
{Fore.GREEN}        >> Aegis-Storm OSINT Framework <<
{Fore.YELLOW}        >> Coded by Elite Wolf 🐺 <<
{Style.RESET_ALL}
    """
    print(banner)
