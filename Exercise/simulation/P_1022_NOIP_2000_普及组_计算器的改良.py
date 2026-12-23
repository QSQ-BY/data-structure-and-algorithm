""" 题目背景
NCL 是一家专门从事计算器改良与升级的实验室，最近该实验室收到了某公司所委托的一个任务：需要在该公司某型号的计算器上加上解一元一次方程的功能。实验室将这个任务交给了一个刚进入的新手 ZL 先生。

题目描述
为了很好的完成这个任务，ZL 先生首先研究了一些一元一次方程的实例：

4+3x=8。
6a−5+1=2−2a。
−5+12y=0。
ZL 先生被主管告知，在计算器上键入的一个一元一次方程中，只包含整数、小写字母及 +、-、= 这三个数学符号（当然，符号“-”既可作减号，也可作负号）。方程中并没有括号，也没有除号，方程中的字母表示未知数。

你可假设对键入的方程的正确性的判断是由另一个程序员在做，或者说可认为键入的一元一次方程均为合法的，且有唯一实数解。

输入格式
一个一元一次方程。

输出格式
解方程的结果（精确至小数点后三位）。

输入输出样例
输入 #1复制

6a-5+1=2-2a
输出 #1复制

a=0.750 """

import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
arr = input().decode().strip()
for i,ch in enumerate(arr):
    if(ch == "="):
        left = arr[:i]
        right = arr[i+1:]
left_coifficient = 0
right_coifficient = 0
left_integer = 0
right_integer = 0
l = len(left)
i = 0
target_ch = ""
while(i<=l-1):
    ch = left[i]
    if(ord("a") <= ord(ch) <= ord("z")):
        if(target_ch == ""):
            target_ch = ch
        coefficient = 0
        length = 1
        if(i == 0 or (ord(left[i-1]) > ord("9") or ord(left[i-1]) < ord("0"))):
            if(i == 0 or left[i-1] == "+"):
                left_coifficient += 1
            else:
                left_coifficient -= 1
            i += 1
            continue
        if(left[i-1] != "-"):
            j = i - 1
            coifficient = 0
            length = 0
            while j >= 0 and '0' <= left[j] <= '9':
                coifficient += int(left[j]) * 10**length
                length += 1
                j -= 1
            if(j == -1):
                sign = 1
            elif(left[j] == "+"):
                sign = 1
            else:
                sign = -1
            left_coifficient += sign*coifficient
    
    if(ord("0") <= ord(ch) <= ord("9")):
        integer = int(left[i])
        if(i == 0):
            sign = 1
        elif(left[i-1] == "+"):
            sign = 1
        else:
            sign = -1
        i = i+1
        while(0<=i<=l-1 and (ord("0") <= ord(left[i]) <= ord("9"))):
            integer = integer*10 + int(left[i])
            i += 1
        if i == l or not ('a' <= left[i] <= 'z'):
            left_integer += sign * integer
        i -= 1
    i += 1

l = len(right)
i = 0
while(i<=l-1):
    ch = right[i]
    if(ord("a") <= ord(ch) <= ord("z")):
        if(target_ch == ""):
            target_ch = ch
        coefficient = 0
        length = 1
        if(i == 0 or (ord(right[i-1]) > ord("9") or ord(right[i-1]) < ord("0"))):
            if(i == 0 or right[i-1] == "+"):
                right_coifficient += 1
            else:
                right_coifficient -= 1
            i += 1
            continue
        if(right[i-1] != "-"):
            j = i - 1
            coifficient = 0
            length = 0
            while j >= 0 and '0' <=right[j] <= '9':
                coifficient += int(right[j]) * 10**length
                length += 1
                j -= 1
            if(j == -1):
                sign = 1
            elif(right[j] == "+"):
                sign = 1
            else:
                sign = -1
            right_coifficient += sign*coifficient
    
    if(ord("0") <= ord(ch) <= ord("9")):
        integer = int(right[i])
        if(i == 0):
            sign = 1
        elif(right[i-1] == "+"):
            sign = 1
        else:
            sign = -1
        i = i+1
        while(0<=i<=l-1 and (ord("0") <= ord(right[i]) <= ord("9"))):
            integer = integer*10 + int(right[i])
            i += 1
        if i == l or not ('a' <= right[i] <= 'z'):
            right_integer += sign * integer
        i -= 1
    i += 1

ans = (right_integer - left_integer)/(left_coifficient - right_coifficient)
if(ans == 0):
    ans = 0.0
print(f"{target_ch}={ans:.3f}")
