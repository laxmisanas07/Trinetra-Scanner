import socket
import threading
import time
from datetime import datetime
import sys

# ==========================================
# 👁️ TRINETRA: PORT SCANNER (Network Tool)
# ==========================================

print(r"""
  _______   _            _             
 |__   __| (_)          | |            
    | |_ __ _ _ __   ___| |_ _ __ __ _ 
    | | '__| | '_ \ / _ \ __| '__/ _` |
    | | |  | | | | |  __/ |_| | | (_| |
    |_|_|  |_|_| |_|\___|\__|_|  \__,_|
    
    >>> The Third Eye of Cyber Reconnaissance <<<
""")

# User se poochna kiske ghar (server) check karna hai
target = input("🌐 Target Website/IP dalo (e.g., scanme.nmap.org): ")

# URL ko IP address mein badalna
try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("\n❌ Error: Host nahi mila! Spelling check kar.")
    sys.exit()

print("-" * 50)
print(f"🚀 Scanning Target: {target_ip}")
print(f"⏳ Scanning started at: {datetime.now()}")
print("-" * 50)

def scan_port(port):
    """Ek darwaza (port) check karne ka logic"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1) # 1 second tak ghanti bajayega
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            # Agar darwaza khula hai
            service = "Unknown"
            if port == 80: service = "HTTP (Web)"
            elif port == 443: service = "HTTPS (Secure Web)"
            elif port == 21: service = "FTP (File Transfer)"
            elif port == 22: service = "SSH (Admin Access)"
            elif port == 3306: service = "MySQL (Database)"
            
            print(f"🔥 OPEN PORT: {port} \t[{service}]")
        s.close()
    except:
        pass

# --- Multi-Threading (Speed Badhane ke liye) ---
threads = []

print("\n🕵️  Scanning Ports 1 to 1024 (Common Ports)...\n")
start_time = time.time()

# 1 se 1024 tak saare ports check karenge
for port in range(1, 1025):
    thread = threading.Thread(target=scan_port, args=(port,))
    threads.append(thread)
    thread.start()

# Sab threads ke khatam hone ka wait karna
for thread in threads:
    thread.join()

end_time = time.time()
print("-" * 50)
print(f"✅ Scanning Complete in {round(end_time - start_time, 2)} seconds.")