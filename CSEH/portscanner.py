import socket

target = input("Enter Hostname/IP: ")

try:
    target_ip = socket.gethostbyname(target)

    print(f"\nScanning {target_ip}")

    for port in range(1, 1025):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        result = sock.connect_ex((target_ip, port))

        if result == 0:
            print(f"Port {port} OPEN")

        sock.close()

except Exception as e:
    print("Error:", e)