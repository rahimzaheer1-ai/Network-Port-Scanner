import socket
from datetime import datetime


target_host = "localhost"


try:
    target_ip = socket.gethostbyname(target_host)
except socket.gaierror:
    print("\n Hostname could not be resolved.")
    exit()


ports_to_scan = [21, 22, 80, 139, 443, 8080]

print("-" * 50)
print(f"Scanning Target: {target_ip}")
print(f"Time Started: {str(datetime.now())}")
print("-" * 50)


for port in ports_to_scan:
    
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    
    s.settimeout(0.5)
    
    
    result = s.connect_ex((target_ip, port))
    
    if result == 0:
        print(f"Port {port}: OPEN")
    else:
        print(f"Port {port}: Closed")
        
   
    s.close()

print("-" * 50)
print("Scan completed successfully.")

