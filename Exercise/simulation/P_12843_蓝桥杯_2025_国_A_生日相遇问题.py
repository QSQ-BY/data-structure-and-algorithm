""" 题目描述
小蓝和小乔是好朋友，他们想知道在未来的日子里，什么时候他们的生日会在同一个星期几。已知小蓝的生日是 m 月 d 
1
​
  日，小乔的生日是 n 月 d 
2
​
  日，请你计算从今年开始（今年为 2025 年），未来 k 年内（包括今年，即年份在区间 [2025,2025+k) 中），他们生日在同一个星期几的年份有哪些。

提示：

闰年的判断规则为：年份能被 4 整除但不能被 100 整除，或能被 400 整除。闰年的 2 月有 29 天，非闰年的 2 月有 28 天。
如果某人的生日是 2 月 29 日，那么在非闰年中，他/她的生日将被视为 2 月 28 日进行计算。
保证输入日期均为合法日期。
输入格式
输入一行包含五个正整数 m,d 
1
​
 ,n,d 
2
​
 ,k，相邻整数之间使用一个空格分隔。

输出格式
输出若干行，每行包含一个整数，表示小蓝和小乔生日在同一个星期几的年份（从今年开始计算，按照年份从小到大的顺序输出）。如果在未来 k 年内没有这样的年份，输出英文 No Answer。

输入输出样例
输入 #1复制

1 16 5 21 8
输出 #1复制

2028
2032
说明/提示
【样例说明】

此样例中，小蓝的生日是 1 月 16 日，小乔的生日是 5 月 21 日。

从 2025 到 2032 年间，满足题意的是：

2028 年，1 月 16 日是星期日，5 月 21 日也是星期日。
2032 年，1 月 16 日是星期五，5 月 21 日也是星期五。
【评测用例规模与约定】

对于 25% 的评测用例，1≤k≤10；

对于 50% 的评测用例，1≤k≤20；

对于 75% 的评测用例，1≤k≤30；

对于所有评测用例，1≤k≤50，1≤m,n≤12，1≤d 
1
​
 ,d 
2
​0 
 ≤31。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

def solution1():
    def is_run(year:int)->bool:
        if((year%4 == 0 and year%100 != 0) or year%400 == 0):
            return True
        else:
            return False
    m,d1,n,d2,k = read()
    days = [0,31,28,31,30,31,30,31,31,30,31,30,31]
    days_run = [0,31,29,31,30,31,30,31,31,30,31,30,31]
    #年份范围为[2025,maximum]
    maximum = 2025 + k - 1

    #保证(m,d1)是较晚的日期
    if(m<n):
        m,n = n,m
        d1,d2 = d2,d1
    if(m == n and d1<d2):
        d1,d2 = d2,d1

    ans = []
    for year in range(2025,maximum+1):
        leap = is_run(year)
        cur_days = days_run if leap else days
        #平年中，2月29日按2月28日计算；不改变原始生日
        cur_d1 = 28 if m == 2 and d1 == 29 and not leap else d1
        cur_d2 = 28 if n == 2 and d2 == 29 and not leap else d2

        if(m == n):
            diff = cur_d1 - cur_d2
        else:
            diff = cur_days[n] - cur_d2 + cur_d1
            #只加两个生日月份之间的完整月份，不包含结束月份m
            for month in range(n+1,m):
                diff += cur_days[month]

        if(diff % 7 == 0):
            ans.append(year)

    if ans:
        print(*ans,sep='\n')
    else:
        print('No Answer')

def solution2():
    def kim(y,m,d):
        leap = y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
        if m == 2 and d == 29 and not leap:
            d = 28
        if m <= 2:
            m += 12
            y -= 1
        w = (d + 2*m + 3*(m+1)//5 + y + y//4 - y//100 + y//400)%7
        return w+1
    m,d1,n,d2,k = read()

    ans = []
    for year in range(2025,2025 + k):
        if(kim(year,m,d1) == kim(year,n,d2)):
            ans.append(year)
    if ans:
        print(*ans, sep='\n')
    else:
        print('No Answer')

#solution1()
solution2()
