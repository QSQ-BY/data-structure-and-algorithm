""" 题目背景
搬运自 http://czoj.com.cn/p/677。数据为民间数据。

题目描述
小 X 有 n 张标有数字的纸牌，第 i 张纸牌上面的数是 a 
i
​
 ，现在小 X 想通过洗牌打乱它们的顺序。

对于一个洗牌后的顺序，小 X 觉得相邻两张纸牌上数的差的绝对值之和越大，牌就洗的 越乱。

举个例子：现在有 4 张纸牌，纸牌上的数依次为 [1,2,3,4]。

假设洗完牌后，纸牌上的数依次 [4,3,2,1]，相邻两张纸牌上数的差的绝对值之和为 ∣4−3∣+∣3−2∣+∣2−1∣=1+1+1=3。

假设洗完牌后，纸牌上的数依次 [2,4,1,3]，相邻两张纸牌上数的差的绝对值之和为 ∣4−2∣+∣4−1∣+∣3−1∣=2+3+2=7。

那么小 X 就会觉得 [2,4,1,3] 的顺序比 [4,3,2,1] 更乱。

小 X 想要问问你，对于所有顺序，相邻两张纸牌上数的差的绝对值之和最大能是多少。

输入格式
第一行 1 个正整数 n，表示纸牌的张数。 第二行 n 个正整数 a 
i
​
 ，表示第 i 张纸牌上的数。注意具有相同数字的纸牌可能有多张。

输出格式
输出一行一个整数，表示答案。

输入输出样例
输入 #1复制

4 
1 2 3 4
输出 #1复制

7
输入 #2复制

5
1 2 3 4 5
输出 #2复制

11
输入 #3复制

10
1 2 3 4 5 6 7 8 9 10
输出 #3复制

49
说明/提示
本题共有 11 个测试点。

保证当测试点编号是偶数时，n 也是偶数。

测试点编号	n	a 
i
​
 
1∼3	1≤n≤10	1≤a 
i
​
 ≤10 
6
 
4∼8	1≤n≤100	1≤a 
i
​
 ≤10
9∼11	1≤n≤10 
5
 	1≤a 
i
​
 ≤10 
6 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

def initial_wrong_solution():
    n = int(input())
    arr = sorted(list(read()))
    if(n == 1):
        print(0)
        sys.exit()
    elif(n == 2):
        print(arr[-1] - arr[0])
        sys.exit()
    left = 1
    right = n- 1
    new_arr = [arr[0]]
    while(left < right):
        new_arr.append(arr[right])
        new_arr.append(arr[left])
        left += 1
        right -= 1
    if(n%2 == 0):
        new_arr.append(arr[right])
    #print(*new_arr)
    if(abs(new_arr[-1] - new_arr[-2]) < abs(new_arr[0] - new_arr[-1])):
        new_arr = [new_arr[-1]] + new_arr[:n-1]

    #print(*new_arr)
    ans = 0
    for i in range(1,n):
        ans += abs(new_arr[i] - new_arr[i-1])
    print(ans)

def correct_solution():
    n = int(input())
    arr = sorted(list(read()))
    if(n == 1):
        print(0)
        sys.exit()

    m = n // 2
    if(n % 2 == 0):
        ans = 2 * (sum(arr[m:]) - sum(arr[:m]))
        ans -= arr[m] - arr[m-1]
    else:
        ans = 2 * (sum(arr[m+1:]) - sum(arr[:m]))
        ans -= min(arr[m] - arr[m-1], arr[m+1] - arr[m])

    print(ans)

correct_solution()