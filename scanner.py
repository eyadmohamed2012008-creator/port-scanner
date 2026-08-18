import socket

target = input("Enter the IP address to scan: ")
start_port = int(input("Enter the starting port: "))
end_port = int(input("Enter the ending port: "))
port_range = range(start_port, end_port)

open_ports = []

for port in port_range:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((target, port))
    if result == 0:
        print(f"Port {port} is open")
        open_ports.append(port)
    sock.close()

if not open_ports:
    print("No open ports found in range.")
else:
    print(f"Found {len(open_ports)} open ports: {open_ports}")

print("Scan complete.")