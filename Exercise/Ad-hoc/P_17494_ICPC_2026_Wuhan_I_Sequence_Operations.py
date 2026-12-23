""" 题目描述
给定一个长度为 n 的非负整数序列 a 
1
​
 ,a 
2
​
 ,⋯,a 
n
​
 ，以及两个长度为 m 的序列 c 
1
​
 ,c 
2
​
 ,⋯,c 
m
​
  和 x 
1
​
 ,x 
2
​
 ,⋯,x 
m
​
 。保证 x 
i
​
  均为正整数。

你需要从 1 到 m 依次顺序执行 m 次操作。在第 i 次操作中，你可以根据 c 
i
​
  的值对当前的序列 a 进行修改：

若 c 
i
​
 =1，那么你只能对所有的 a 
j
​
  执行 a 
j
​
 ←mex(a 
j
​
 ,x 
i
​
 )。
若 c 
i
​
 =2，那么你只能对所有的 a 
j
​
  执行 a 
j
​
 ←gcd(a 
j
​
 ,x 
i
​
 )。
若 c 
i
​
 =0，你可以自由选择执行上述两种操作中的任意一种。
在所有 m 次操作执行完毕后，判断最后能不能让序列 a 中的所有数都相等。

关于运算 mex 和 gcd 的额外说明如下：

定义二元操作 mex(u,v) 表示不等于 u 且不等于 v 的最小非负整数。例如：mex(0,1)=2，mex(2,2)=0。
对于最大公约数 gcd，特别定义 gcd(0,x)=x。
输入格式
输入包含多组测试数据。第一行包含一个整数 T（1≤T≤10 
4
 ），表示测试数据组数。

对于每组测试数据：

第一行包含两个整数 n,m（1≤n,m≤3×10 
5
 ），分别表示序列 a 的长度和操作的次数。
第二行包含 n 个非负整数 a 
1
​
 ,a 
2
​
 ,⋯,a 
n
​
 （0≤a 
j
​
 ≤10 
9
 ），表示初始序列。
接下来 m 行，第 i 行包含两个整数 c 
i
​
 ,x 
i
​
 （0≤c 
i
​
 ≤2，1≤x 
i
​
 ≤10 
9
 ），表示第 i 次操作的类型参数和数值参数。
保证所有测试数据中 ∑n≤3×10 
5
  且 ∑m≤3×10 
5
 。

输出格式
对于每组测试数据输出一行。如果在所有操作结束后能让所有数都相等，则输出 “Yes”；否则输出 “No”。

输入输出样例
输入 #1复制

7
8 6
3 1 4 1 5 9 2 6
0 1
0 1
0 4
0 5
0 1
0 4
3 1
0 1 2
1 1
3 1
0 1 2
2 1
4 2
3 3 5 0
1 1
2 3
2 2
3 0
2 4
2 2
4 2
3 0 2 0
1 1
1 3
3 4
1 4 0
1 1
1 1
0 4
2 2
输出 #1复制

Yes
No
Yes
No
No
No
Yes
说明/提示
对于第一组数据：在第一次操作时，选择执行 gcd 操作，序列将变为 [1,1,1,1,1,1,1,1]。在后续的 5 次操作中，你无论选择什么操作，序列元素始终会保持一致，因此输出 “Yes”。

对于第二组数据：唯一的一次操作是 c 
1
​
 =1，x 
1
​
 =1，你只能选择 mex 操作。

a 
1
​
 ←mex(0,1)=2
a 
2
​
 ←mex(1,1)=0
a 
3
​
 ←mex(2,1)=0
最终序列变为 [2,0,0]，无法让所有数字相等，输出 “No”。
 """

import sys
from math import gcd

input = sys.stdin.buffer.readline


def read():
    return map(int, input().split())

t = int(input())
for _ in range(t):
    n, m = read()
    arr = list(read())
    c = []#1mex 2gcd 0自由选择
    x = []

    for _ in range(m):
        new_c, new_x = read()
        c.append(new_c)
        x.append(new_x)

    have_gcd = False
    can_equal = False
    for operation in c:
        if have_gcd and operation != 2:
            can_equal = True
            break
        if operation != 1:
            have_gcd = True

    if can_equal:
        print("Yes")
        continue

    mixed = 0 in arr and any(arr)#判断数组当中是否同时存在0和非0
    answer = False

    for free_operation in (1, 2):
        last_mex_x = 0
        common_gcd = 0

        for i in range(m):
            operation = c[i]
            if operation == 0:
                operation = free_operation

            if operation == 1:
                last_mex_x = x[i]
            else:
                common_gcd = gcd(common_gcd, x[i])

        #存在last_mex_x说明数组中有有效的mex
        if last_mex_x:
            if not mixed:
                answer = True
                break

            value = 2 if last_mex_x == 1 else 1
            if gcd(value, common_gcd) == common_gcd:
                answer = True
                break
        else:
            target = gcd(arr[0], common_gcd)
            if all(gcd(value, common_gcd) == target for value in arr):
                answer = True
                break

    print("Yes" if answer else "No")
