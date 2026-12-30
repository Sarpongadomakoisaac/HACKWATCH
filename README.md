# HACKWATCH

AI-powered Intrusion Detection System that automatically detects hackers, alerts the owner, and protects important data on websites, laptops, and phones.

## Features
- AI model trained with Random Forest
- Detects hacker login behaviour
- Alerts owner when attack is detected
- Blocks suspicious login
- Installable on Kali Linux

## Installation on Kali Linux
~~~bash
git clone https://github.com/Sarpongadomakoisaac/HACKWATCH.git
cd HACKWATCH
chmod +x install.sh
sudo ./install.sh
~~~

## Usage
~~~bash
hackwatch
~~~

Then open http://127.0.0.1:5000

## Files
- index.html - Dashboard
- dataset.csv - Training data
- train.py - Train AI model
- app.py - Flask API server
- install.sh - Kali Linux installer
- requirements.txt - Python packages
