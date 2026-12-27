""" 题目描述
小蓝的班上有 n 个人，一次考试之后小蓝想统计同学们的成绩，第 i 名同学的成绩为 a 
i
​
 。当小蓝统计完前 x 名同学的成绩后，他可以从 1∼x 中选出任意 k 名同学的成绩，计算出这 k 个成绩的方差。小蓝至少要检查多少个人的成 绩，才有可能选出 k 名同学，他们的方差小于一个给定的值 T？ 提示：k 个数 v 
1
​
 ,v 
2
​
 ,⋯,v 
k
​
  的方差 σ 
2
  定义为：σ 
2
 = 
k
∑ 
i=1
k
​
 (v 
i
​
 − 
v
ˉ
 ) 
2
 
​
 ，其中  
v
ˉ
  表示 v 
i
​
  的平均值， 
v
ˉ
 = 
k
∑ 
i=1
k
​
 v 
i
​
 
​
 。

输入格式
输入的第一行包含三个正整数 n,k,T，相邻整数之间使用一个空格分隔。

第二行包含 n 个正整数 a 
1
​
 ,a 
2
​
 ,⋯,a 
n
​
 ，相邻整数之间使用一个空格分隔。

输出格式
输出一行包含一个整数表示答案。如果不能满足条件，输出 −1。

输入输出样例
输入 #1复制

5 3 1
3 2 5 2 3
输出 #1复制

4
说明/提示
检查完前三名同学的成绩后，只能选出 3,2,5，方差为 1.56；

检查完前四名同学的成绩后，可以选出 3,2,2，方差为 0.22<1，所以答案为 4。

对于 10% 的评测用例，保证 1≤n,k≤10 
2
 ；
对于 30% 的评测用例，保证 1≤n,k≤10 
3
 ；
对于所有评测用例，保证 1≤n,k≤10 
5
 ，1≤T≤2 
31
 −1，1≤a 
i
​
 ≤n。 """
import sys
from itertools import accumulate
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

#检查是否能够选出k个学生保证这些学生的方差小于limit
def check(n:int,arr:list,limit:int)->int:
    #最后选出的值一定是在排序数组中连续的
    arr.sort()
    prefix1 = [0,*accumulate(arr)]
    arr = [i**2 for i in arr]
    prefix2 = [0,*accumulate(arr)]
    for left in range(n-k+1):
        right = left + k -1
        cur = (prefix2[right+1] - prefix2[left])/k - (prefix1[right+1] - prefix1[left])**2/(k**2)
        if(cur < limit):
            return 1
    return 0

n,k,limit = read()
arr = list(read())
#方差= 平方的均值减去均值的平方
left = k
right = n+1
while(left < right):
    #10二分模型
    mid = (left + right)//2
    if(check(mid,arr[:mid],limit) == 1):
        right = mid
    else:
        left = mid + 1
if(left >= n + 1):
    print(-1)
else:
    print(left)