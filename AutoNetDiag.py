
# 1. Is Net Interface Active///////////////////////
# - Asigned Ip Adapter
# - Error: Device or Cable
#///////////////////////////////////////////////////////////////////////////

import socket

def get_local_ip():
# Returns the local IP the device uses to connect to the net, returns none if theres no interface
  
  s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
  try:

    
    # (UDP) IT doesnt send packages, it just asks the system the interface that would be used to reach a destiny.
    s.connect(("8.8.8.8",80))

    return s.getsockname()[0]

  except OSError:
  
    return None

  finally:
    s.close()

def check_interfaz():


# 2. LoopBack ////////////////////////////////////
# Is TCP/IP ok?
# Error: TCP/IP


# 3. Gateway//////////////////////////////////////////
# Router ping,  
# Error: Local network (Cable, switch, Router, Wi-Fi)

# 4. Ping to a public IP///////////////////////////////////////
# 8.8.8.8 or 1.1.1.1 (double check if)
# Error: Router or ISP

# 5. DNS Resolution////////////////////////////////////////////
# Solve a name like google.com
# Error: DNS

# 6. Conectibity by name////////////////////////////


# 7. Concrete Service/////////////////////////////////////////
# Test a tcp port, like 443 to check firewall blockages


# 8. If everything good, SPEEDTEST//////////////////////////////////////////////////////////////////
#
