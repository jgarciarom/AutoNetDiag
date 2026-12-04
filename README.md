# AutoNetDiag
Automated network diagnostic tool for real-time connectivity testing, latency monitoring, and troubleshooting. (WIP)

## Functionalities
AutoNetDiag will check the connection of your device following 7 phases:

1. Check if the network inteface is active. (Done)
2. Do a loopback to see if the TCP/IP pile is is broken.
3. Send a ping to the router to see if the problem is part of the local network.
4. Send a ping to a public IP (like 8.8.8.8 or 1.1.1.1) to check the gateway, the router and the Internet Service Provider.
5. Check if the DNS resolution works correctly.
6. Send a ping to a named conexión to finally check if everything works end to end.
7. Check a concrete TCP port, to see posible firewall blockages.

On top of this, the script will run a speedtest to get download and upload speeds.

As this script is still a WIP, more things will be added to make ir more precise with time. My idea is to make this script a full on program.
