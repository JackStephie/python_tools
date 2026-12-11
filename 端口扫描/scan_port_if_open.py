import socket

for p in range(0,1025):
    try:
        s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        s.settimeout(0.5)
    
        result = s.connect_ex(('127.0.0.1',p))
        if result == 0: 
            print(f"{p}端口是开着的")
    finally:
        s.close()