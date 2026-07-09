def run(target):
    # هذه قائمة بأشهر "الدوك" (Dorks) للبحث عن ملفات حساسة
    dorks = [
        f"site:{target} filetype:pdf",
        f"site:{target} filetype:log",
        f"site:{target} intitle:index.of",
        f"site:{target} ext:env OR ext:sql OR ext:xml",
        f"site:{target} inurl:admin OR inurl:config"
    ]

    report = f"[*] Generating Advanced Search Dorks for: {target}\n"

    for dork in dorks:
        # تحويل النص إلى رابط بحث جوجل
        encoded_dork = dork.replace(" ", "+").replace(":", "%3A")
        link = f"https://www.google.com/search?q={encoded_dork}"
        report += f"\n[>] {dork}\n[Link]: {link}\n"

    return report
