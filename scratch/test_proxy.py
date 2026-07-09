import urllib.request
import urllib.error
import json

url = "http://localhost:5173/api/proxy/google/v1/chat/completions"
# We add Content-Length and Accept-Encoding to see if it causes a 500 error on the SvelteKit proxy.
data = {
    "model": "gemini-1.5-flash",
    "messages": [{"role": "user", "content": "hello"}]
}
body_bytes = json.dumps(data).encode('utf-8')

headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer fake-key",
    "Content-Length": str(len(body_bytes)),
    "Accept-Encoding": "gzip, deflate, br"
}

req = urllib.request.Request(
    url, 
    data=body_bytes, 
    headers=headers,
    method='POST'
)

try:
    print("Sending POST request to proxy with browser headers...")
    with urllib.request.urlopen(req) as response:
        print(f"Status Code: {response.status}")
        print("Response body:")
        print(response.read().decode('utf-8')[:2000])
except urllib.error.HTTPError as e:
    print(f"HTTPError: {e.code} {e.reason}")
    print("Response body:")
    print(e.read().decode('utf-8')[:2000])
except Exception as e:
    print(f"Error: {e}")
