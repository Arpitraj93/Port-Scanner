import socket

def scan_port(ip, port):
    """Attempt to connect to a port and return open/closed."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        sock.connect((ip, port))
        return True
    except:
        return False

def main():
    print("=== Simple Python Port Scanner ===")
    target_ip = input("Enter target IP address: ")

    print(f"\nScanning {target_ip}...\n")

    for port in range(1, 1025):  # Scan first 1024 ports
        if scan_port(target_ip, port):
            print(f"[OPEN] Port {port}")
        else:
            pass  # Do not print closed ports

    print("\nScan complete.")

if __name__ == "__main__":
    main()
