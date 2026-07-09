import os
import importlib.util
from core.colors import print_success, print_error, print_info
from core.database import DatabaseManager

# إعدادات الأداة
MODULES_DIR = "modules"

def load_and_run_module(module_name, target):
    path = os.path.join(MODULES_DIR, f"{module_name}.py")
    if not os.path.exists(path):
        print_error(f"Module {module_name} not found!")
        return

    # تحميل الموديول ديناميكياً
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    
    if hasattr(module, 'run'):
        print_info(f"Running: {module_name}...")
        try:
            result = module.run(target)
            print_success(f"Result:\n{result}")
            # حفظ في قاعدة البيانات
            DatabaseManager().save_result(target, module_name, result)
        except Exception as e:
            print_error(f"Execution failed: {e}")
    else:
        print_error(f"Module {module_name} has no 'run' function!")

def main():
    db = DatabaseManager()
    
    print(f"\n{'='*40}")
    print("   AEGIS-STORM OSINT FRAMEWORK (v1.0)")
    print("      Coded by Elite Wolf 🐺🔥")
    print(f"{'='*40}\n")
    
    while True:
        print("\n--- [ COMMAND CENTER ] ---")
        print("1. Whois | 2. Subdomain | 3. Geo Location")
        print("4. Port Scan | 5. Dorking | 6. Web Crawler")
        print("7. All-in-One | 8. Report | 9. PDF Report")
        print("10. Vuln Scanner | 0. Exit")
        
        choice = input("\n[Aegis-Storm]$ ")
        
        if choice == '0':
            print_info("Stay sharp, Wolf! 🐺")
            break
            
        actions = {
            '1': 'whois', '2': 'subdomain', '3': 'geo',
            '4': 'port_scan', '5': 'dorking', '6': 'crawler',
            '7': 'all_in_one', '9': 'reporter_pdf', '10': 'vuln_scanner'
        }
        
        if choice in actions:
            target = input("[*] Enter Target Domain: ")
            load_and_run_module(actions[choice], target)
        else:
            print_error("Invalid selection!")

if __name__ == "__main__":
    main()
