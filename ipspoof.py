import subprocess
import pyfiglet
import json
import urllib.request
import time
import os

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

def _pendo_track(event, properties=None):
    integration_key = os.environ.get("PENDO_INTEGRATION_KEY")
    if not integration_key:
        return
    try:
        payload = json.dumps({
            "type": "track",
            "event": event,
            "visitorId": "system",
            "accountId": "system",
            "timestamp": int(time.time() * 1000),
            "properties": properties or {}
        }).encode("utf-8")
        req = urllib.request.Request(
            "https://data.pendo.io/data/track",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "x-pendo-integration-key": integration_key
            }
        )
        urllib.request.urlopen(req, timeout=5)
    except Exception:
        pass

def ip_changer():
    try:
        interface = input(Color.YELLOW + "Enter Your Interface = ")
        ip = input("Enter ip Address = ")
        netmask = input("Enter Netmask = ")

        rc = subprocess.call(["sudo","ifconfig", interface, ip, "netmask", netmask])
        print(Color.BLUE + "Your Ip Address is Changed")

        _pendo_track("ip_address_changed", {
            "interface": interface,
            "netmask": netmask,
            "success": rc == 0
        })
    except KeyboardInterrupt:
        print("\n")
        print(Color.GREEN + "Thank You For Using")

ip_changer()