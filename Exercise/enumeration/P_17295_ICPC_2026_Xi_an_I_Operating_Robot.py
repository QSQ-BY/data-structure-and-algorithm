""" 题目描述
在一个平面直角坐标系上有一个机器人。初始时机器人位于 (0,0)，Yuki 想要通过一系列指令使机器人到达 (x,y)。

具体而言，一个指令串为仅包含 01 的字符串：

0 表示向右移动一步，即令机器人的位置由 (a,b) 变为 (a+1,b)。
1 表示向上移动一步，即令机器人的位置由 (a,b) 变为 (a,b+1)。
现在，Yuki 有一个仅包含 012 的长度为 n 的指令串 s=s 
1
​
 …s 
n
​
 。Yuki 需要先将这个指令串的 2 都替换成 0 或 1，然后机器人会按照如下规则进行操作：

对于每个非负整数 i，在第 i 秒时，若机器人不位于 (x,y)，则机器人会执行指令串的第 ((imodn)+1) 个指令。
Yuki 希望找到一种替换方式，使得在机器人能够到达 (x,y) 的基础上，指令串的字典序尽可能小。你需要帮助 Yuki 求出，字典序最小的满足条件的替换后的指令串，或报告不存在满足条件的指令串。

输入格式
本题包含多组测试数据。

第一行包含一个正整数 t (1≤t≤10 
5
 )，表示测试数据组数。

对于每组测试数据：

第一行包含三个整数 n,x,y (1≤n≤10 
6
 , 0≤x,y≤10 
18
 )。
第二行包含一个长度为 n 的字符串 s (s 
i
​
 ∈{0,1,2})。
保证所有测试数据中 n 的总和不超过 10 
6
 。

输出格式
对于每组测试数据，输出一行：

若不存在满足条件的指令串，则输出一个整数 −1。
若存在满足条件的指令串，则输出一个长度为 n 的字符串，表示字典序最小的满足条件的替换后的指令串。
输入输出样例
输入 #1复制

6
5 2 4
01111
5 3 3
02221
5 3 3
00022
6 1 0
011201
4 8 7
2020
5 0 0
22102
输出 #1复制

01111
00111
-1
011001
-1
00100
说明/提示
对于第 1 组测试数据：

初始时机器人位于 (0,0)，指令串为 01111。
按照操作规则，机器人会依次移动到 (1,0),(1,1),(1,2),(1,3),(1,4),(2,4)。
由于机器人到达了 (2,4)，故 01111 是一个满足条件的替换后的指令串。可以证明，01111 是字典序最小的满足条件的替换后的指令串，因此答案即为 01111。
对于第 2 组测试数据：

初始时机器人位于 (0,0)，我们将指令串 02221 替换为 00111。
按照操作规则，机器人会依次移动到 (1,0),(2,0),(2,1),(2,2),(2,3),(3,3)。
由于机器人到达了 (3,3)，故 00111 是一个满足条件的替换后的指令串。可以证明，00111 是字典序最小的满足条件的替换后的指令串，因此答案即为 00111。
对于第 3 组测试数据：

可以证明，不存在任意一种指令串的替换方式能够使得机器人到达 (3,3)。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

t = int(input())
for _ in range(t):
    n,endx,endy = read()
    operation = input().decode().strip()
    prefix_x = [0]*n#表示在i位置之前一共可以让机器人在x方向上移动几步
    prefix_y = [0]*n#表示在i位置之前一共可以让机器人在y方向上移动几步
    prefix_t = [0]*n#一共有多少个可以自由选择的步数
    for i,ch in enumerate(operation):
        if(i!= 0):
            prefix_x[i] = prefix_x[i-1]
            prefix_y[i] = prefix_y[i-1]
            prefix_t[i] = prefix_t[i-1]
        if(ch == "0"):
            prefix_x[i] += 1
        elif(ch == "1"):
            prefix_y[i] += 1
        else:
            prefix_t[i] += 1
        
    #假如说没有后续循环可以走，直接在一轮把所有都走完
    if(endx + endy == 0):#不需要移动，2全填0
        print(operation.replace("2","0"))
        continue
    found = False
    for i in range(n):
        x = prefix_x[i]
        y = prefix_y[i]
        free = prefix_t[i]
        x_diff = endx - x
        y_diff = endy - y
        #只能往正方向走，差值不能为负
        if(x_diff < 0 or y_diff < 0):
            continue
        if(free != x_diff + y_diff):
            continue
        #此时自由位置一定和差位置相等，说明找到了解法
        ans = list(operation)#每次用新的副本，避免污染
        for j in range(i,-1,-1):
            if(ans[j] == "2"):
                if(y_diff != 0):
                    ans[j] = "1"
                    y_diff -= 1
                    continue
                if(x_diff != 0):
                    ans[j] = "0"
                    x_diff -= 1
                    continue
        for j in range(i+1,n):
            if(ans[j] == "2"):
                ans[j] = "0"
        print("".join(ans))
        found = True
        break
    if(found):
        continue
    #此时有一定找不到一个一次到达无需循环的解
    if(prefix_x[-1] > endx or prefix_y[-1] > endy):
        print(-1)
        continue
    if(prefix_x[-1]+prefix_y[-1]+prefix_t[-1] > endx + endy):
        print(-1)
        continue
    #需要循环：总步数L固定，k为整轮数，r为最后一轮走的前缀长度
    X = prefix_x[-1]
    T = prefix_t[-1]
    L = endx + endy
    k = L // n
    r = L % n
    px = prefix_x[r-1] if r > 0 else 0
    pt = prefix_t[r-1] if r > 0 else 0
    v = endx - k*X - px#定值v
    #a表示全串有几个2变成0，ar表示前缀里有几个2变成0，要求k*a+ar=v，取(ar,a)最大
    best = None
    for a in range(T+1):
        ar = v - k*a
        if(max(0, pt-(T-a)) <= ar <= min(a, pt)):
            if(best is None or (ar, a) > best):
                best = (ar, a)
    if(best is None):
        print(-1)
        continue
    ar, a = best
    ans = list(operation)
    pre_zero = ar#前缀还需要填0的个数
    suf_zero = a - ar#后缀还需要填0的个数
    for j in range(n):
        if(ans[j] != "2"):
            continue
        if(j < r):
            if(pre_zero > 0):
                ans[j] = "0"
                pre_zero -= 1
            else:
                ans[j] = "1"
        else:
            if(suf_zero > 0):
                ans[j] = "0"
                suf_zero -= 1
            else:
                ans[j] = "1"
    print("".join(ans))
