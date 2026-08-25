import subprocess
import pyfiglet
import json
import time
import os
from urllib.request import Request, urlopen


def pendo_track(event_name, properties=None):
    """Send a server-side track event to Pendo."""
    # TODO: Set PENDO_INTEGRATION_KEY environment variable with your Pendo integration key
    integration_key = os.environ.get("PENDO_INTEGRATION_KEY", "")
    if not integration_key:
        return
    try:
        data = json.dumps({
            "type": "track",
            "event": event_name,
            "visitorId": "system",
            "accountId": "system",
            "timestamp": int(time.time() * 1000),
            "properties": properties or {},
        }).encode("utf-8")
        req = Request(
            "https://data.pendo.io/data/track",
            data=data,
            headers={
                "Content-Type": "application/json",
                "x-pendo-integration-key": integration_key,
            },
        )
        urlopen(req, timeout=5)
    except Exception:
        pass

class Color:
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'

text = pyfiglet.figlet_format("Ip_Changer")
print(Color.RED,text)
def ip_changer():
    try:
        interface = input(Color.YELLOW + "Enter Your Interface = ")
        ip = input("Enter ip Address = ")
        netmask = input("Enter Netmask = ")

        subprocess.call(["sudo","ifconfig", interface, ip, "netmask", netmask])
        print(Color.BLUE + "Your Ip Address is Changed")

        pendo_track("ip_address_changed", {
            "interface": interface,
            "netmask": netmask,
            "success": True,
        })
    except KeyboardInterrupt:
        print("\n")
        print(Color.GREEN + "Thank You For Using")

ip_changer()