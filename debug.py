with open('src/routes/api/proxy/[...path]/+server.ts', 'r', encoding='utf-8') as f:
    c = f.read()
print('Found:', repr('from /utils/api-headers' in c))
lines = [line for line in c.split(chr(10)) if 'from ' in line and 'api-headers' in line]
print('Lines:', repr(lines))
