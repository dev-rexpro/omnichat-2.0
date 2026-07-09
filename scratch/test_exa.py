import urllib.request
import urllib.error
import json

url = "https://mcp.exa.ai/mcp"
data = {
    "method": "initialize",
    "params": {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {"name": "test", "version": "1.0"}
    },
    "jsonrpc": "2.0",
    "id": 1
}
body = json.dumps(data).encode('utf-8')

print("1. Testing with lowercase 'content-type'...")
req1 = urllib.request.Request(url, data=body, method='POST')
req1.add_header('content-type', 'application/json')
try:
    with urllib.request.urlopen(req1) as res:
        print(f"Success! Status: {res.status}")
except urllib.error.HTTPError as e:
    print(f"Failed: {e.code} {e.reason}")
    print(e.read().decode('utf-8'))
except Exception as e:
    print(f"Error: {e}")

print("\n2. Testing with capitalized 'Content-Type'...")
req2 = urllib.request.Request(url, data=body, method='POST')
req2.add_header('Content-Type', 'application/json')
try:
    with urllib.request.urlopen(req2) as res:
        print(f"Success! Status: {res.status}")
except urllib.error.HTTPError as e:
    print(f"Failed: {e.code} {e.reason}")
    print(e.read().decode('utf-8'))
except Exception as e:
    print(f"Error: {e}")
