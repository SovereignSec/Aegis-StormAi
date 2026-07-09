#!/bin/bash

echo "[*] Installing Aegis-Storm dependencies..."
pkg update && pkg upgrade -y
pkg install python -y

echo "[*] Installing Python requirements..."
pip install -r requirements.txt

chmod +x main.py

echo "[+] Aegis-Storm is ready to hunt! 🐺"
echo "[+] Run it with: python main.py"
