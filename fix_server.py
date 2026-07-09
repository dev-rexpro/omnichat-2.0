with open('src/routes/api/proxy/[...path]/+server.ts', 'r', encoding='utf-8') as f:
    c = f.read()
old = chr(39)+'/utils/api-headers'+chr(39)
new = chr(39)+'/utils/api-headers'+chr(39)
print('Old:', repr(old))
print('Found:', old in c)
c = c.replace(old, new)
with open('src/routes/api/proxy/[...path]/+server.ts', 'w', encoding='utf-8') as f:
    f.write(c)
print('fixed')
