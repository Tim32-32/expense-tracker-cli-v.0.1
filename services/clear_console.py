import os
import platform

def clear_console():
    if platform.system() == "Windows":
        os.system("cls")
    elif platform.system() in ["Linux", "Darwin"]:  # Darwin = macOS
        os.system("clear")
    else:
        print("\n" * 100)  # fallback