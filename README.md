# 🔧 MAC Changer Tool  
A simple and effective Python tool to change the MAC address of a network interface on Linux.  
Created by **Marouane** for ethical hacking, security testing, and educational use.

---

## 🚀 Features
- Change your MAC address instantly  
- View the current MAC before and after modification  
- Clean and simple command-line interface  
- Works on most Linux distributions  
- Perfect for pentesting labs (Kali, Parrot, Ubuntu…)

---

## 🛠 Requirements
- Python 3.x  
- Linux-based OS  
- Root privileges (sudo)

---

## 📦 Installation
Clone the repository:

```bash
git clone https://github.com/marouane044/macchanger.git
cd macchanger
```

## ▶️ Usage

Run the script with sudo:
```bash
sudo python3 macchanger.py -i eth0 -m 00:11:22:33:44:55
```

Example:
```bash
sudo python3 macchanger.py -i wlan0 -m AA:BB:CC:DD:EE:FF
```

## 💡 Arguments

Argument	Description
-i, Network interface to modify (eth0, wlan0, etc.)
-m, New MAC address to apply

## 🔍 Example Output
```bash
[+] The Current Mac Address Is : aa:bb:cc:11:22:1f
[+] Changing Mac Address for eth0 to aa:bb:cc:dd:ee:ff
[+] Successfully Changed the Mac Address for eth0 to aa:bb:cc:dd:ee:ff
```
## ⚠️ Disclaimer

This tool is built for ethical hacking, cybersecurity learning, and controlled environments only.
If you're here to level up your skills — awesome.
If you're thinking about using it on networks you don’t own or have permission to test — that’s illegal, detectable, and gets you caught fast.

Use responsibly, hack smart, stay legal.

## 👤 Author

Vegex_77
If you use this tool, feel free to give the repo a ⭐ on GitHub!
