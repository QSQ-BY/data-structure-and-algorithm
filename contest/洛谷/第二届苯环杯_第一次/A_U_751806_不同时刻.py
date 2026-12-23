""" 题目描述
小苯正在观察一个采用 24 小时制的电子时钟。时钟按照 ab:cd 的格式显示时刻，其中 ab 表示小时，cd 表示分钟；小时和分钟不足两位时，均在前面补一个 0。

例如，凌晨 1 时 5 分显示为 01:05，下午 3 时 28 分显示为 15:28。

小苯将显示中的四个数字依次记为 a,b,c,d。如果这四个数字两两不同，就称这个时刻为特殊时刻。

例如，12:34 是特殊时刻；12:13 中数字 1 出现了两次，不是特殊时刻。冒号不参与比较。

你的任务就是求出，从 00:00 到 23:59（含两个端点），共有多少个特殊时刻。每个时刻只按小时和分钟计数，不考虑秒。

输入格式
无

输出格式
这是一道结果填空题，没有输入。请提交一份完整程序，输出一个整数，表示所求时刻的数量。不要输出其他内容。

输入输出样例
无 """
import sys
input = sys.stdin.buffer.readline
result = 644
def solution():
    ans = 0
    def istime(a,b,c,d):
        if(a == 0 and b == 0):
            return False
        if(a == 2 and b >= 4):
            return False
        return True
    for a in range(3):
        for b in range(10):
            for c in range(6):
                for d in range(10):
                    if(a != b and a!= c and a != d and b != c and b!= d and c!= d and istime(a,b,c,d)):
                        ans += 1
    print(ans)
#sulution()
print(result)