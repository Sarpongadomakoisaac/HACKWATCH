#!/bin/bash

echo "[+] Installing HACKWATCH on Kali Linux..."

sudo apt update
sudo apt install -y python3 python3-pip git

pip3 install -r requirements.txt --break-system-packages

echo "[+] Training AI model..."
python3 train.py

echo '#!/bin/bash
cd /opt/HACKWATCH
python3 app.py' | sudo tee /usr/local/bin/hackwatch > /dev/null

sudo chmod +x /usr/local/bin/hackwatch
sudo mkdir -p /opt/HACKWATCH
sudo cp -r . /opt/HACKWATCH/

echo "[+] Done! Run HACKWATCH with this command:"
echo "hackwatch"
