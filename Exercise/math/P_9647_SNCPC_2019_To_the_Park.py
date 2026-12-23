""" 题目描述
宝宝和他的 (n−1) 个同学要去公园。为了方便，他们的老师梦想格子将学生从 1 到 n 编号，并决定将学生分成一些小组，每组恰好由两个学生组成。

由于某种原因，梦想格子要求同组的两个学生的编号必须有一个大于 1 的公约数。注意，每个学生最多只能属于一个小组，并且不需要每个学生都属于一个小组。

请帮助梦想格子组成尽可能多的小组。

输入格式
有多个测试用例。输入的第一行包含一个整数 T，表示测试用例的数量。对于每个测试用例：

第一行且唯一一行包含一个整数 n (1≤n≤10 
5
 )，表示学生的数量。

保证所有测试用例的 n 之和不超过 10 
6
 。

输出格式
对于每个测试用例，输出一行。该行首先包含一个整数 k，表示小组的数量，然后是 2k 个整数 a 
1
​
 ,a 
2
​
 ,…,a 
2k
​
 ，表示学生 a 
1
​
  和 a 
2
​
  属于同一小组，学生 a 
3
​
  和 a 
4
​
  属于同一小组，以此类推。行内的整数由空格分隔。如果有多个有效答案，可以输出其中任何一个。

请不要在每行的末尾输出多余的空格，否则你的解决方案可能会被认为不正确！

翻译来自于：ChatGPT。

输入输出样例
输入 #1复制

3
1
4
6
输出 #1复制

0
1 2 4
2 2 4 3 6 """
import sys
input = sys.stdin.buffer.readline

t = int(input())
maximum = 10**5
is_prime = [True]*(maximum+1)
is_prime[0] = is_prime[1] = False
for i in range(2,maximum+1):
    if(is_prime[i] == False):
        continue
    for j in range(2*i,maximum+1,i):
        is_prime[j] = False

for _ in range(t):
    n = int(input())
    if(n<=3):
        print(0)
        continue
    groups = []
    ans = 0
    used = [False]*(n+1)
    for i in range(n//2,2,-1):
        if(is_prime[i] == False):
            continue
        lst = [m for m in range(i,n+1,i) if not used[m]]
        if(len(lst)%2 == 1):
            lst.remove(2*i)
        for m in lst:
            used[m] = True
        groups += lst
        ans += len(lst)//2
    #2单独进行讨论因为2是质数
    lst = [m for m in range(2,n+1,2) if not used[m]]
    if(len(lst)%2 == 1):
        lst.pop()
    groups += lst
    ans += len(lst)//2

    groups = [ans] + groups
    print(*groups)