import sys
input = sys.stdin.buffer.readline

def read():
    return map(int,input().split())
n = int(input())
arr = list(read())
cur = arr[0]
length = 1
ans = []
flag = True
for i in range(1,n):
    number = arr[i]
    if(number == cur):
        length += 1
    else:
        if(flag == True):
            for j in range(length):
                ans.append(length - j)
            flag = False
        else:
            for j in range(length):
                ans.append(min(j+1,length - j))
        cur = number
        length = 1
for i in range(1,length+1):
    ans.append(i)
print(*ans)
