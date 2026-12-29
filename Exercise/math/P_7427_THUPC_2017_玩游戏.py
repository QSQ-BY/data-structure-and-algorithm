""" 题目描述
ljcc 和他的学妹在玩游戏，这个游戏共有 n 轮，在第 i 轮获胜会获得 i 分，没有平局。

现在给出 ljcc 和学妹的得分，求是否有一种方案符合当前得分。

输入格式
从标准输入读入数据。

输入一行输入两个数 a,b 代表 ljcc 和学妹的得分。

输出格式
输出到标准输出。

若有解，在一行输出一组合法的解。第一个数代表游戏总共进行了 n 轮，之后若干个数表示 ljcc 在哪些局获胜了，每两个数用单个空格隔开，行末不允许有空格。若没有合法解输出 No。

输入输出样例
输入 #1复制

10 5
输出 #1复制

5 1 2 3 4
说明/提示
由于 SPJ 问题，禁止输出行末空格、回车。

a,b≤2 
31
 −1,1≤n≤10 
5
 

版权信息
来自 THUPC（THU Programming Contest学程序设计竞赛）2017。 """
#1 2 3 4 5 
import sys
from math import isqrt
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
a,b = read()
x = a + b
#0 = n**2 + n - 2*x
#(-1 + isqrt(1 + 8*x))//2
if(x == 0 or isqrt(1+8*x) * isqrt(1+8*x) != 1+8*x):
    sys.stdout.write("No")
    sys.exit()

n = (-1 + isqrt(1 + 8*x))//2
maximum = n*(n+1)//2
ans = [n]  # ans[1:] 是降序
for i in range(n,0,-1):
    if(i <= a):
        ans.append(i)
        a -= i
sys.stdout.write(' '.join(map(str, [n] + ans[:0:-1])))
