import os, hashlib, time, subprocess

WATCH_FOLDER = "protected_files"
hashes = {}

def file_hash(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def scan():
    current = {}
    if not os.path.exists(WATCH_FOLDER):
        os.makedirs(WATCH_FOLDER)
    for name in os.listdir(WATCH_FOLDER):
        path = os.path.join(WATCH_FOLDER, name)
        if os.path.isfile(path):
            current[name] = file_hash(path)
    return current

print("[HACKWATCH] Monitor started. Watching:", WATCH_FOLDER)
hashes = scan()
print("[HACKWATCH] Protected files:", list(hashes.keys()))

while True:
    time.sleep(5)
    new_hashes = scan()
    for name, h in new_hashes.items():
        if name not in hashes:
            print(f"[ALERT] New file added: {name}")
        elif hashes[name] != h:
            print(f"[ALERT] File changed by someone: {name}")
    for name in hashes:
        if name not in new_hashes:
            print(f"[ALERT] File deleted: {name}")
    hashes = new_hashes
