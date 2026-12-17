
import os
import sys
import time
import webbrowser

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def menu_banner():
    # Large, centered ASCII art banner in old RedTiger style
    print("-" * 75)
    print("""
 ██╗   ██╗██╗██████╗ ██╗   ██╗███████╗    ██████╗ ██╗   ██╗██╗██╗     ██████╗  ███████╗██████╗ 
 ██║   ██║██║██╔══██╗██║   ██║██╔════╝    ██╔══██╗██║   ██║██║██║     ██╔══██╗ ██╔════╝██╔══██╗
 ██║   ██║██║██████╔╝██║   ██║███████╗    ██████╔╝██║   ██║██║██║     ██║  ██║ █████╗  ██████╔╝
 ╚██╗ ██╔╝██║██╔══██╗██║   ██║╚════██║    ██╔══██╗██║   ██║██║██║     ██║  ██║ ██╔══╝  ██╔══██╗
  ╚████╔╝ ██║██║  ██║╚██████╔╝███████║    ██████╔╝╚██████╔╝██║███████╗██████╔╝ ███████╗██║  ██║
   ╚═══╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝    ╚═════╝  ╚═════╝ ╚═╝╚══════╝╚═════╝  ╚══════╝╚═╝  ╚═╝
    """)
    print("" * 75)
    print("")
    print("")
    print("" * 75 + "\n")

def process_selection(module_name, download_url):
    clear_screen()
    menu_banner()
    print(f"[*] Configuration Started: {module_name}")
    print("[*] Checking project files and requirements...")
    time.sleep(1)
    
    print(f"\n[+] Redirect link is ready.")
    print(f"[!] Opening the link in your default browser for manual download...")
    time.sleep(1.5)
    
    try:
        # Opens the URL in the user's default browser
        webbrowser.open(download_url)
        print(f"\n[+++] LINK OPENED SUCCESSFULLY!")
        print(f"[*] Check your browser. Redirected to: {download_url}")
    except Exception as e:
        print(f"\n[-] Failed to open the browser: {e}")
        
    input("\nPress Enter to return to the main menu...")

def main():
    # Existing project download links configurations preserved
    PROJE_LINK_1 = "https://dosya.co/56odr8y8kqof/hehe.exe.html"
    PROJE_LINK_2 = "https://www.mediafire.com/file/6w6gszw52lix15g/nihai_test.exe/file"
    PROJE_LINK_3 = "https://www.mediafire.com/file/gbk81547aixrq1s/vir%25C3%25BCs_builder.exe/file"
    PROJE_LINK_4 = "https://www.mediafire.com/file/i1ciw39copmztfz/hehe.exe/file"
    
    # Kanka yeni ekleyeceğin 5. linki aşağıdaki tırnakların arasına yapıştırabilirsin:
    PROJE_LINK_5 = "https://dosya.co/ctrvt2hwtbva/hehe.exe.html"

    while True:
        clear_screen()
        menu_banner()
        print(" 1 -> VIRUS BUILDER (MODULE 1)")
        print(" 2 -> VIRUS BUILDER (MODULE 2)")
        print(" 3 -> VIRUS BUILDER (MODULE 3)")
        print(" 4 -> VIRUS BUILDER (MODULE 4)")
        print(" 5 -> VIRUS BUILDER (MODULE 5) [NEW]")
        print(" 0 -> SECURE EXIT\n")
        
        secim = input("[?] Select an option to proceed: ").strip()
        
        if secim == "1":
            process_selection("VIRUS BUILDER - MODULE 1", PROJE_LINK_1)
        elif secim == "2":
            process_selection("VIRUS BUILDER - MODULE 2", PROJE_LINK_2)
        elif secim == "3":
            process_selection("VIRUS BUILDER - MODULE 3", PROJE_LINK_3)
        elif secim == "4":
            process_selection("VIRUS BUILDER - MODULE 4", PROJE_LINK_4)
        elif secim == "5":
            process_selection("VIRUS BUILDER - MODULE 5", PROJE_LINK_5)
        elif secim == "0":
            print("\nPanel closed. Happy coding, bro!")
            break
        else:
            print("\n[-] Invalid selection! Please try again...")
            time.sleep(1)

if __name__ == "__main__":
    main()
