import socket
import subprocess
import psutil


def network_info():
        print("\n=== Network Information ===")

        hostname = socket.gethostname()
        print("Host Name:" , hostname)

        interfaces = psutil.net_if_addrs()

        for interface, addresses in interfaces.items():
            for address in addresses:
                if address.family == socket.AF_INET:
                    print("\nInterface:" , interface)
                    print("IP Address:" , address.address)
                    print("Subnet Mask:" , address.netmask)
        
        print("\nDefault Gateway:" , get_gateway())
        print("\nDNS Servers:" , get_dns_servers())

def get_dns_servers():
    result = subprocess.run(["ipconfig" , "/all"], capture_output=True, text=True)
    dns_server = []
    collecting = False

    for line in result.stdout.splitlines():

        if "DNS Servers" in line:
            collecting = True

            server = line.split(":" , 1)[-1].strip()
            if server:
                dns_server.append(server)

        elif collecting:
            if line.startswith(" "):
                server = line.strip()
                if server:
                    dns_server.append(server)
            else:
                collecting = False

    return dns_server

def get_gateway():
    result = subprocess.run(["ipconfig"], capture_output=True, text=True)
    lines = result.stdout.splitlines()
    for line in result.stdout.splitlines():
     for line in lines:
        if "Default Gateway" in line:
            gateway = line.split(":")[-1].strip()
            if gateway:
                 return gateway