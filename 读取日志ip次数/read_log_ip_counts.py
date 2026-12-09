ips=[]
with open('log.txt','r',encoding='utf-8') as f:
    for line in f:
      ips.append(line.split(' - - ')[0])
print(ips)
counts={}
for ip in ips:
   counts[ip]=counts.get(ip,0)+1
print(counts)