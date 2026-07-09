with open('src/routes/api/proxy/[...path]/+server.ts', 'r', encoding='utf-8') as f:
    c = f.read()
line = [line for line in c.split(chr(10)) if 'api-headers' in line][0]
idx = line.index('api-headers')
print('Context:', repr(line[max(0,idx-20):idx+30]))
print('Bytes around quotes:', [hex(ord(ch)) for ch in line[max(0,idx-20):idx+30]])
