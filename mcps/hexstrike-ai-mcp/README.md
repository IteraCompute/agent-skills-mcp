# HexStrike AI MCP v6.0.0

## Prerequisites
- Isolated security testing environment (e.g., Kali Linux VM/container)
- Python 3.8+ and external security CLI tools (`nmap`, `nuclei`, `sqlmap`, etc.)

## Setup
```bash
git clone https://github.com/0x4m4/hexstrike-ai.git
cd hexstrike-ai
git checkout d689933ff579d839c676c82b231f8e98326c5f04
python3 -m venv hexstrike-env
source hexstrike-env/bin/activate
pip3 install -r requirements.txt
python3 hexstrike_server.py --port 8888
```

## Client Config
Point `args` to your cloned `hexstrike_mcp.py` path and ensure `hexstrike_server.py` is only reachable locally (`127.0.0.1:8888`), as the Flask backend has no built-in authentication.
