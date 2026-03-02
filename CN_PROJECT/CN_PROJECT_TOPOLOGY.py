import math

SEGMENT_SIZE_BYTES = 1500
AS_INTERNAL = 65001

class NexusSubnets:
    
    LAN_MASK = "255.255.255.128"
    WAN_LINK_MASK = "255.255.255.252"

    KHI_LAN_CIDR = "192.168.10.0/25"
    ISB_LAN_CIDR = "192.168.20.0/25"
    LHR_LAN_CIDR = "192.168.30.0/25"
    
    KHI_ROUTER_GATEWAY = "192.168.10.1"
    ISB_ROUTER_GATEWAY = "192.168.20.1"
    LHR_ROUTER_GATEWAY = "192.168.30.1"

    CLOUD_LAN_CIDR = "20.0.0.0/24"
    CLOUD_LAN_MASK = "255.255.255.0"
    CLOUD_ROUTER_LAN_IP = "20.0.0.1"
    
    KHI_CLOUD_LINK_CIDR = "10.0.0.0/30"
    KHI_ROUTER_CLOUD_IP = "10.0.0.1"
    CLOUD_ROUTER_WAN_IP = "10.0.0.2"

    KHI_ISB_LINK_CIDR = "10.0.0.4/30"
    KHI_ROUTER_ISB_IP = "10.0.0.5"
    ISB_ROUTER_KHI_IP = "10.0.0.6"

    ISB_LHR_LINK_CIDR = "10.0.0.8/30"
    ISB_ROUTER_LHR_IP = "10.0.0.9"
    LHR_ROUTER_ISB_IP = "10.0.0.10"



class DeviceRosters:
    
    CLOUD_SERVERS = [
        {"Name": "Web Server (IaaS)", "IP": "20.0.0.10", "Service": "Web/HTTP"},
        {"Name": "Email Server (IaaS)", "IP": "20.0.0.11", "Service": "Email/SMTP/POP3"},
    ]
    
    KHI_DEVICES = [
        {"Name": "PC-PT Network Admin", "Department": "IT/NetOps", "IP": "192.168.10.10", "Email": "networkadmin@cloud.com"},
        {"Name": "Laptop-PT IT Support", "Department": "IT/NetOps", "IP": "192.168.10.11", "Email": "itsupport@cloud.com"},
        {"Name": "Laptop-PT Server Analyst", "Department": "IT/NetOps", "IP": "192.168.10.12", "Email": "serveranalyst@cloud.com"},
        {"Name": "PC-PT CEO", "Department": "Executive", "IP": "192.168.10.120", "Email": "ceo@cloud.com"},
        {"Name": "Laptop-PT Exec Secretary", "Department": "Executive", "IP": "192.168.10.121", "Email": "execsecretary@cloud.com"},
        {"Name": "Laptop-PT Strategy Lead", "Department": "Executive", "IP": "192.168.10.122", "Email": "strategylead@cloud.com"},
    ]
    
    ISB_DEVICES = [
        {"Name": "Laptop-PT Sales Manager", "Department": "Sales", "IP": "192.168.20.10", "Email": "salesmanager@cloud.com"},
        {"Name": "PC-PT Sales Analyst", "Department": "Sales", "IP": "192.168.20.11", "Email": "salesanalyst@cloud.com"},
        {"Name": "PC-PT Sales Specialist", "Department": "Sales", "IP": "192.168.20.12", "Email": "salesspecialist@cloud.com"},
        {"Name": "PC-PT HR Director", "Department": "HR", "IP": "192.168.20.120", "Email": "hrdirector@cloud.com"},
        {"Name": "Laptop-PT HR Assistant", "Department": "HR", "IP": "192.168.20.121", "Email": "hrassistant@cloud.com"},
        {"Name": "Laptop-PT HR Trainee", "Department": "HR", "IP": "192.168.20.122", "Email": "hrtrainee@cloud.com"},
    ]

    LHR_DEVICES = [
        {"Name": "Laptop-PT CAO", "Department": "Accounts", "IP": "192.168.30.10", "Email": "cao@cloud.com"},
        {"Name": "PC-PT Senior Accountant", "Department": "Accounts", "IP": "192.168.30.11", "Email": "senioraccountant@cloud.com"},
        {"Name": "PC-PT Auditor", "Department": "Accounts", "IP": "192.168.30.12", "Email": "auditor@cloud.com"},
        {"Name": "PC-PT CFO", "Department": "Finance", "IP": "192.168.30.120", "Email": "cfo@cloud.com"},
        {"Name": "Laptop-PT Finance Analyst", "Department": "Finance", "IP": "192.168.30.121", "Email": "financeanalyst@cloud.com"},
        {"Name": "Laptop-PT Finance Trainee", "Department": "Finance", "IP": "192.168.30.122", "Email": "financetrainee@cloud.com"},
    ]


class LinkParameters:
    
    WAN_CAPACITY_Mbps = 50.0
    WAN_DELAY_ms = 10.0
    WAN_QUEUE_CAPACITY_SEGMENTS = 50 

    INTER_BRANCH_CAPACITY_Mbps = 20.0
    INTER_BRANCH_DELAY_ms = 5.0

    LAN_CAPACITY_Mbps = 1000.0
    LAN_DELAY_ms = 0.5

class RoutingConfig:
    
    RIP_NETWORKS = [
        NexusSubnets.KHI_LAN_CIDR,      
        NexusSubnets.ISB_LAN_CIDR,      
        NexusSubnets.LHR_LAN_CIDR,      
        NexusSubnets.CLOUD_LAN_CIDR,
        NexusSubnets.KHI_CLOUD_LINK_CIDR,
        NexusSubnets.KHI_ISB_LINK_CIDR, 
        NexusSubnets.ISB_LHR_LINK_CIDR, 
    ]
    
    KHI_ROUTER_CONFIG = {
        "RIP_Advertised": [NexusSubnets.KHI_LAN_CIDR, NexusSubnets.KHI_CLOUD_LINK_CIDR, NexusSubnets.KHI_ISB_LINK_CIDR],
    }
    
    ISB_ROUTER_CONFIG = {
        "RIP_Advertised": [NexusSubnets.ISB_LAN_CIDR, NexusSubnets.KHI_ISB_LINK_CIDR, NexusSubnets.ISB_LHR_LINK_CIDR],
    }
    
    LHR_ROUTER_CONFIG = {
        "RIP_Advertised": [NexusSubnets.LHR_LAN_CIDR, NexusSubnets.ISB_LHR_LINK_CIDR],
    }
    
    CLOUD_ROUTER_CONFIG = {
        "RIP_Advertised": [NexusSubnets.CLOUD_LAN_CIDR, NexusSubnets.KHI_CLOUD_LINK_CIDR],
    }


if __name__ == "__main__":
    
    print("--- NexusCloud Hybrid Network Topology Summary (RIPv2 Only) ---")
    print(f"Routing Protocol: RIPv2 | Internal AS: {AS_INTERNAL}")
    print(f"LAN Subnet Mask: {NexusSubnets.LAN_MASK} (/25)")
    print("-" * 60)
    
    print("--- 1. CLOUD SERVICE SERVERS (20.0.0.x/24) ---")
    for server in DeviceRosters.CLOUD_SERVERS:
        print(f"  - {server['Name']}: IP {server['IP']} | Service: {server['Service']}")
    
    print("-" * 60)

    print("--- 2. KARACHI HQ DEVICES (192.168.10.x/25) ---")
    print(f"KHI Router Gateway: {NexusSubnets.KHI_ROUTER_GATEWAY}")
    for device in DeviceRosters.KHI_DEVICES:
        print(f"  - {device['Name']} ({device['Department']}): IP {device['IP']} | Email: {device['Email']}")
        
    print("-" * 60)

    print("--- 3. ISLAMABAD BRANCH DEVICES (192.168.20.x/25) ---")
    print(f"ISB Router Gateway: {NexusSubnets.ISB_ROUTER_GATEWAY}")
    for device in DeviceRosters.ISB_DEVICES:
        print(f"  - {device['Name']} ({device['Department']}): IP {device['IP']} | Email: {device['Email']}")
        
    print("-" * 60)
    
    print("--- 4. LAHORE BRANCH DEVICES (192.168.30.x/25) ---")
    print(f"LHR Router Gateway: {NexusSubnets.LHR_ROUTER_GATEWAY}")
    for device in DeviceRosters.LHR_DEVICES:
        print(f"  - {device['Name']} ({device['Department']}): IP {device['IP']} | Email: {device['Email']}")
        
    print("-" * 60)
    
    print("--- 5. WAN LINKS & IPs ---")
    print(f"KHI ({NexusSubnets.KHI_ROUTER_CLOUD_IP}) <-> CLOUD ({NexusSubnets.CLOUD_ROUTER_WAN_IP}) [{NexusSubnets.KHI_CLOUD_LINK_CIDR}] (50 Mbps)")
    print(f"KHI ({NexusSubnets.KHI_ROUTER_ISB_IP}) <-> ISB ({NexusSubnets.ISB_ROUTER_KHI_IP}) [{NexusSubnets.KHI_ISB_LINK_CIDR}] (20 Mbps)")
    print(f"ISB ({NexusSubnets.ISB_ROUTER_LHR_IP}) <-> LHR ({NexusSubnets.LHR_ROUTER_ISB_IP}) [{NexusSubnets.ISB_LHR_LINK_CIDR}] (20 Mbps)")

    print("-" * 60)
    
    print("--- 6. RIPv2 Advertised Networks (7 Networks) ---")
    for net in RoutingConfig.RIP_NETWORKS:
        print(f"  - {net}")