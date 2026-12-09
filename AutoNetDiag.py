print=======================================================================
print                        AutoNetDiag
print                       by Jgarciarom
print=======================================================================

# 1. Is Net Interface Active///////////////////////
# - Asigned Ip Adapter
# - Error: Device or Cable
#///////////////////////////////////////////////////////////////////////////

import socket
#python native library

def get_local_ip():
# Returns the local IP the device uses to connect to the net, returns none if theres no interface
  
  s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
  try:
    # (UDP) IT doesnt send packages, it just asks the system the interface that would be used to reach a destiny.
    s.connect(("8.8.8.8",80))
    return s.getsockname()[0]
  except OSError:
    #ERROR:
    return None
  finally:
    s.close()

def check_interface():
  # Check ip there is a valid local IP
  ip = get_local_ip()
  
  if ip is None:
    print("[ERROR] There is no network interface active")
    print("Check the router or plane mode")
    return False
    
  if ip.startswith("169.254"):
    print(f"[ERROR] APIPA adress ({ip}): the device  did not receive an IP via DHCP")
    print("Check the router or the DHCP server")
    return False

  if ip.startswith("127."):
    print(f"[ERROR] Only loopback address ({ip}): no real network")
    return False

  print(f"[OK] Active interface, Local IP: {ip}")
  return True

if __name__=="__main__":
  check_interface()

# 2. LoopBack ////////////////////////////////////
# Is TCP/IP ok?
# Error: TCP/IP
import platform
import subprocess

def ping(host,count=2):
  param = "-n" if platform.system().lower() == "windows" else "-c"
  try:
    result = subprocess.run(
      ["ping", param, str(count), host],
      capture_output=True,
      text=True,
      timeout=10,
    )
    return result.returncode == 0
  except subprocess.TimeoutExpired:
    return False

def check_loopback():
  if not ping("127.0.0.1"):
    print("[ERROR] Loopback ping failed: local TCP/IP stack is broken")
    print("        Check the network driver, firewall or OS network config")
    return False

  print("[OK] Loopback (127.0.0.1) responds")
  return True

if __name__ == "__main__":
  check_loopback()


# 3. Gateway//////////////////////////////////////////
# Router ping,  
# Error: Local network (Cable, switch, Router, Wi-Fi)

import platform
import re
import socket
import subprocess

def ping (host, count=2):
  param = "-n" if platform.system().lower() == "windows" else "-c"
  try:
    result = subprocess.run(
      ["ping", param, str(count), host],
      capture_output=True,
      text=True,
      timeout=10,
    )
    return result.returncode == 0 and "ttl=" in result.stdout.lower()
  except subprocess.TimeoutExpired:
    return False

# 4. Ping to a public IP///////////////////////////////////////
# 8.8.8.8 or 1.1.1.1 (double check if)
# Error: Router or ISP

INTERNET_TARGETS = ["8.8.8.8" , "1.1.1.1"]

def check_internet():
  for target in INTERNET_TARGETS:
    if ping(target):
      print(f"[OK] Internet reachable by IP ({target} responds)")
      return True

  print("[ERROR] No Internet access by IP")
  print("        The gateway responds, so check the router's WAN link or ISP")
  return False

if __name__ == "__main__":
  check_internet()


# 5. DNS Resolution////////////////////////////////////////////
# Solve a name like google.com
# Error: DNS


# 6. Conectibity by name////////////////////////////


# 7. Concrete Service/////////////////////////////////////////
# Test a tcp port, like 443 to check firewall blockages


# 8. If everything good, SPEEDTEST//////////////////////////////////////////////////////////////////
#
