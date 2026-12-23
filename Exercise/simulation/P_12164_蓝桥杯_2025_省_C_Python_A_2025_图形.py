import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n,m = read()
cnt,remain = divmod(m,4)
g = [[]for _ in range(n)]
s = "2025"
g[0] = "2025"*cnt + s[:remain]
index= remain
for i in range(1,n):
    g[i] = g[i-1][1:] + s[index]
    index= (index+1)%4

for row in g:
    print(row)