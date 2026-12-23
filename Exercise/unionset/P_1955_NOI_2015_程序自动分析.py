""" 题目描述
在实现程序自动分析的过程中，常常需要判定一些约束条件是否能被同时满足。

考虑一个约束满足问题的简化版本：假设 x 
1
​
 ,x 
2
​
 ,x 
3
​
 ,⋯ 代表程序中出现的变量，给定 n 个形如 x 
i
​
 =x 
j
​
  或 x 
i
​
 

=x 
j
​
  的变量相等/不等的约束条件，请判定是否可以分别为每一个变量赋予恰当的值，使得上述所有约束条件同时被满足。例如，一个问题中的约束条件为：x 
1
​
 =x 
2
​
 ,x 
2
​
 =x 
3
​
 ,x 
3
​
 =x 
4
​
 ,x 
4
​
 

=x 
1
​
 ，这些约束条件显然是不可能同时被满足的，因此这个问题应判定为不可被满足。

现在给出一些约束满足问题，请分别对它们进行判定。

输入格式
输入的第一行包含一个正整数 t，表示需要判定的问题个数。注意这些问题之间是相互独立的。

对于每个问题，包含若干行：

第一行包含一个正整数 n，表示该问题中需要被满足的约束条件个数。接下来 n 行，每行包括三个整数 i,j,e，描述一个相等/不等的约束条件，相邻整数之间用单个空格隔开。若 e=1，则该约束条件为 x 
i
​
 =x 
j
​
 。若 e=0，则该约束条件为 x 
i
​
 

=x 
j
​
 。

输出格式
输出包括 t 行。

输出文件的第 k 行输出一个字符串 YES 或者 NO（字母全部大写），YES 表示输入中的第 k 个问题判定为可以被满足，NO 表示不可被满足。

输入输出样例
输入 #1复制

2
2
1 2 1
1 2 0
2
1 2 1
2 1 1
输出 #1复制

NO
YES
输入 #2复制

2
3
1 2 1
2 3 1
3 1 1
4
1 2 1
2 3 1
3 4 1
1 4 0
输出 #2复制

YES
NO
说明/提示
【样例解释 1】

在第一个问题中，约束条件为：x 
1
​
 =x 
2
​
 ,x 
1
​
 

=x 
2
​
 。这两个约束条件互相矛盾，因此不可被同时满足。

在第二个问题中，约束条件为：x 
1
​
 =x 
2
​
 ,x 
1
​
 =x 
2
​
 。这两个约束条件是等价的，可以被同时满足。

【样例说明 2】

在第一个问题中，约束条件有三个：x 
1
​
 =x 
2
​
 ,x 
2
​
 =x 
3
​
 ,x 
3
​
 =x 
1
​
 。只需赋值使得 x 
1
​
 =x 
2
​
 =x 
3
​
 ，即可同时满足所有的约束条件。

在第二个问题中，约束条件有四个：x 
1
​
 =x 
2
​
 ,x 
2
​
 =x 
3
​
 ,x 
3
​
 =x 
4
​
 ,x 
4
​
 

=x 
1
​
 。由前三个约束条件可以推出 x 
1
​
 =x 
2
​
 =x 
3
​
 =x 
4
​
 ，然而最后一个约束条件却要求 x 
1
​
 

=x 
4
​
 ，因此不可被满足。

【数据范围】

所有测试数据的范围和特点如下表所示：

测试点编号	n 的规模	i,j 的规模	约定
1	1≤n≤10	1≤i,j≤10 
4
 	1≤t≤10
e∈{0,1}
2
3	1≤n≤100
4
5	1≤n≤10 
5
 
6
7
8	1≤n≤10 
5
 	1≤i,j≤10 
9
 
9
10
 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
class UnionSet:
    def __init__(self,n:int):
        self.parent = list(range(n))
        self.size = [1]*n
    def find(self,x:int):
        root = x
        while(self.parent[root] != root):
            root = self.parent[root]
        while(self.parent[x] != x):
            next_x = self.parent[x]
            self.parent[x] = root
            x = next_x
        return root

    def merge(self,a:int,b:int):
        root_a = self.find(a)
        root_b = self.find(b)
        if(root_a == root_b):
            return 0
        if(self.size[root_a] > self.size[root_b]):
            root_a,root_b = root_b,root_a
        self.parent[root_a] = root_b
        self.size[root_b] += self.size[root_a]
        return 1

t = int(input())
for _ in range(t):
    n = int(input())
    check = []
    u = UnionSet(2*n)
    cur = 0
    index = {}
    for _ in range(n):
        i,j,operation = read()
        if(operation == 0):
            check.append((i,j))
            continue
        if(i in index):
            i = index[i]
        else:
            index[i] = cur
            i = cur
            cur += 1
        if(j in index):
            j = index[j]
        else:
            index[j] = cur
            j = cur
            cur += 1
        u.merge(i,j)
    yes = True
    for (i,j) in check:
        if(i == j):
            yes = False
            break
        if(i not in index or j not in index):
            continue
        i = index[i]
        j = index[j]
        root_i = u.find(i)
        root_j = u.find(j)
        if(root_i == root_j):
            yes = False
            break
    if(yes == True):
        print("YES")
    else:
        print("NO")
