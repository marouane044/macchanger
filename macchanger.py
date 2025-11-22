#!/usr/bin/env python3
# ----------------------------------------------------------
# MAC Changer Tool
# Author: Vegex_77
# GitHub: https://github.com/marouane044 (optional)
# Description: Simple utility to change MAC address on Linux
# ----------------------------------------------------------

import subprocess
import optparse
import re


# Function To Get Arguments From User [network_interface and new mac_address]
def get_arguments():
    parser = optparse.OptionParser()
    parser.add_option("-i", dest="network_interface", help="This Place For The Network Interface")
    parser.add_option("-m", dest= "mac_address", help="This Place For The New Mac Address")
    options, arguments = parser.parse_args()

# Handle Missing Arguments
    if not options.network_interface:
        parser.error("[-] Specify The Network Interface, Type -h For Help")

    if not options.mac_address:
        parser.error("[-] Specify The New Mac Address, Type -h For Help")

    return options

# Function To Get The Old Mac Address
def get_old_mac(network_interface):
    ifconfig_result = subprocess.check_output("ifconfig "+ network_interface ,shell=True).decode("UTF-8")
    old_mac = re.search(r'\w\w:\w\w:\w\w:\w\w:\w\w:\w\w', ifconfig_result)
    print ("[+] The Current Mac Address Is : " + old_mac[0])

# The Main Function To Change The Mac Address
def mac_changer(network_interface, mac_address):
    subprocess.call("ifconfig " + network_interface + " down", shell=True)
    subprocess.call("ifconfig " + network_interface + " hw ether " + mac_address, shell=True)
    subprocess.call("ifconfig " + network_interface + " up", shell=True)
    print("[+] Changing Mac Address for " + network_interface + " to " + mac_address)

# Function To Get The New Mac Address
def get_mac(network_interface):
    ifconfig_result = subprocess.check_output("ifconfig "+ network_interface ,shell=True).decode("UTF-8")
    new_mac = re.search(r'\w\w:\w\w:\w\w:\w\w:\w\w:\w\w', ifconfig_result)
    return new_mac

# Function To Test If The Operation Successfully Done
def test_mac(new_mac):
    if new_mac[0] == options.mac_address:
        print("[+] Successfully Changed the Mac Address for " + options.network_interface + " to " + options.mac_address)
    else:
        print("Something Went Wrong....")

# Main Execution
options = get_arguments()
get_old_mac(options.network_interface)
mac_changer(options.network_interface,options.mac_address)
new_mac = get_mac(options.network_interface)
test_mac(new_mac)
