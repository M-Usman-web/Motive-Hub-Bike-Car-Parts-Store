import urllib.request
import json
import os

web_dir = 'web'
if not os.path.exists(web_dir):
    os.makedirs(web_dir)

print("Fetching latest release of sqlite3.wasm...")
releases = json.loads(urllib.request.urlopen("https://api.github.com/repos/simolus3/sqlite3.dart/releases/latest").read())
wasm_url = next(asset["browser_download_url"] for asset in releases["assets"] if asset["name"] == "sqlite3.wasm")

print(f"Downloading sqlite3.wasm from {wasm_url}...")
urllib.request.urlretrieve(wasm_url, os.path.join(web_dir, 'sqlite3.wasm'))

print("Downloading sqflite_sw.js...")
js_url = 'https://raw.githubusercontent.com/tekartik/sqflite/master/packages/sqflite_common_ffi_web/lib/src/sw/sqflite_sw.js'
urllib.request.urlretrieve(js_url, os.path.join(web_dir, 'sqflite_sw.js'))

print("Done downloading web binaries!")
