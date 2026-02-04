#!/usr/bin/env python3
"""
remote-access - Set up remote access to your PC from anywhere
Supports SSH tunnels, ngrok, RustDesk, and TeamViewer
"""
import sys
import subprocess
import json
import os
from pathlib import Path

CONFIG_FILE = Path(__file__).parent / "config.json"

def setup_ssh_tunnel(server_host, server_port=22):
    """Setup reverse SSH tunnel (PC connects TO server, server controls PC)"""
    print("🔐 Reverse SSH Tunnel Setup")
    print("")
    print("On YOUR PC, run this command:")
    print(f"  ssh -R 2222:localhost:22 root@{server_host}")
    print("")
    print("This creates a tunnel so I can SSH back to your PC via port 2222")
    print("")
    print("Once connected, I can access your PC at: localhost:2222")
    return True

def setup_ngrok(port=3389):
    """Setup ngrok for remote desktop access"""
    print("🌐 Ngrok Remote Desktop Setup")
    print("")
    print("1. Install ngrok on your PC:")
    print("   https://ngrok.com/download")
    print("")
    print("2. Sign up at ngrok.com and get your auth token")
    print("")
    print("3. On YOUR PC, run:")
    print(f"   ngrok authtoken YOUR_TOKEN")
    print(f"   ngrok tcp {port}")
    print("")
    print("4. Ngrok will give you a URL like: tcp://0.tcp.ngrok.io:12345")
    print("   Send me that URL and I can connect!")
    return True

def setup_rustdesk():
    """Setup RustDesk (free TeamViewer alternative)"""
    print("🖥️ RustDesk Setup (Recommended)")
    print("")
    print("1. Download RustDesk on your PC:")
    print("   https://rustdesk.com/")
    print("")
    print("2. Install and run it")
    print("")
    print("3. You'll see an ID and Password")
    print("   Example: ID: 123 456 789 | Password: abcd1234")
    print("")
    print("4. Send me the ID and Password")
    print("   I can connect using RustDesk client!")
    return True

def setup_teamviewer():
    """Setup TeamViewer"""
    print("🖥️ TeamViewer Setup")
    print("")
    print("1. Download TeamViewer on your PC:")
    print("   https://www.teamviewer.com/")
    print("")
    print("2. Install and run it (no account needed for quick access)")
    print("")
    print("3. You'll see an ID and Password")
    print("   Example: Your ID: 123 456 789 | Password: abcd1234")
    print("")
    print("4. Send me the ID and Password")
    print("   I can connect remotely!")
    return True

def setup_ssh_server():
    """Guide to setup SSH server on Windows"""
    print("🔧 Enable SSH Server on Windows")
    print("")
    print("Option 1: OpenSSH (Built into Windows 10/11)")
    print("  1. Open PowerShell as Admin")
    print("  2. Run: Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0")
    print("  3. Run: Start-Service sshd")
    print("  4. Run: Set-Service -Name sshd -StartupType 'Automatic'")
    print("")
    print("Option 2: Use WSL + SSH")
    print("  1. Install WSL: wsl --install")
    print("  2. In WSL: sudo apt install openssh-server")
    print("  3. Start SSH: sudo service ssh start")
    print("")
    print("Then use ngrok or reverse tunnel to expose it")
    return True

def connect_to_pc(method, connection_info):
    """Connect to PC using provided credentials"""
    if method == "rustdesk":
        print(f"🖥️ RustDesk Connection")
        print(f"   ID: {connection_info.get('id')}")
        print(f"   Password: {connection_info.get('password')}")
        print("")
        print("To connect from VPS:")
        print("  1. Install RustDesk: https://rustdesk.com/")
        print(f"  2. Enter ID: {connection_info.get('id')}")
        print(f"  3. Enter Password: {connection_info.get('password')}")
        print("  4. Click Connect!")
        
    elif method == "teamviewer":
        print(f"🖥️ TeamViewer Connection")
        print(f"   ID: {connection_info.get('id')}")
        print(f"   Password: {connection_info.get('password')}")
        print("")
        print("To connect from VPS:")
        print("  1. Install TeamViewer")
        print(f"  2. Enter Partner ID: {connection_info.get('id')}")
        print(f"  3. Enter Password: {connection_info.get('password')}")
        print("  4. Click Connect!")
        
    elif method == "ngrok":
        url = connection_info.get('url')
        print(f"🌐 Ngrok Connection")
        print(f"   URL: {url}")
        print("")
        if "tcp://" in url:
            # Extract host and port
            parts = url.replace("tcp://", "").split(":")
            host = parts[0]
            port = parts[1]
            print(f"To connect via RDP:")
            print(f"  rdesktop {host}:{port}")
            print(f"  # or")
            print(f"  xfreerdp /v:{host}:{port}")
            
    elif method == "ssh":
        print(f"🔐 SSH Connection")
        print(f"   Host: {connection_info.get('host')}")
        print(f"   Port: {connection_info.get('port', 22)}")
        print(f"   User: {connection_info.get('user', 'user')}")
        print("")
        print(f"To connect:")
        print(f"  ssh {connection_info.get('user')}@{connection_info.get('host')} -p {connection_info.get('port', 22)}")
        
    return True

def main():
    if len(sys.argv) < 2:
        print("🖥️ Remote Access - Control Your PC from VPS")
        print("")
        print("Usage:")
        print(f"  {sys.argv[0]} setup-ssh <server_ip>    # Reverse SSH tunnel")
        print(f"  {sys.argv[0]} setup-ngrok [port]        # Ngrok tunnel")
        print(f"  {sys.argv[0]} setup-rustdesk            # RustDesk remote desktop")
        print(f"  {sys.argv[0]} setup-teamviewer          # TeamViewer")
        print(f"  {sys.argv[0]} setup-ssh-server          # Enable SSH on Windows")
        print(f"  {sys.argv[0]} connect <method> <info>   # Connect using credentials")
        print("")
        print("Recommended:")
        print("  • Easiest: rustdesk or teamviewer")
        print("  • Most secure: SSH tunnel")
        print("  • Flexible: ngrok")
        print("")
        print("Examples:")
        print(f'  {sys.argv[0]} setup-rustdesk')
        print(f'  {sys.argv[0]} connect rustdesk "id:123456789,password:abcd1234"')
        sys.exit(0)
    
    command = sys.argv[1]
    
    if command == "setup-ssh":
        if len(sys.argv) < 3:
            print("❌ Missing server IP")
            print(f"Usage: {sys.argv[0]} setup-ssh <server_ip>")
            sys.exit(1)
        setup_ssh_tunnel(sys.argv[2])
    
    elif command == "setup-ngrok":
        port = int(sys.argv[2]) if len(sys.argv) > 2 else 3389
        setup_ngrok(port)
    
    elif command == "setup-rustdesk":
        setup_rustdesk()
    
    elif command == "setup-teamviewer":
        setup_teamviewer()
    
    elif command == "setup-ssh-server":
        setup_ssh_server()
    
    elif command == "connect":
        if len(sys.argv) < 4:
            print("❌ Missing method or connection info")
            sys.exit(1)
        
        method = sys.argv[2]
        # Parse connection info (format: "key:value,key:value")
        info_str = sys.argv[3]
        info = {}
        for pair in info_str.split(","):
            if ":" in pair:
                k, v = pair.split(":", 1)
                info[k] = v
        
        connect_to_pc(method, info)
    
    else:
        print(f"❌ Unknown command: {command}")
        sys.exit(1)

if __name__ == "__main__":
    main()
