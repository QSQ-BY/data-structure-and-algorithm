""" 题目描述
数独是一个非常简单的任务。一个包含 9 行和 9 列的正方形表格被分成了 9 个小的 3x3 方块，如图所示。一些单元格中写有从 1 到 9 的十进制数字。其他单元格为空。目标是以从 1 到 9 的十进制数字填充空单元格，每个单元格一个数字，使得每行、每列和每个标记的 3x3 子方块中都出现从 1 到 9 的所有数字。编写一个程序来解决给定的数独任务。



输入格式
输入数据将以测试用例的数量开始。对于每个测试用例，将跟随 9 行，对应于表格的行。在每一行上，给出一个正好包含 9 个十进制数字的字符串，对应于该行中的单元格。如果一个单元格为空，则用 0 表示。

输出格式
对于每个测试用例，你的程序应该以与输入数据相同的格式打印解决方案。空单元格必须按照规则填充。如果解不唯一，则程序可以打印其中任何一个。

翻译来自于：ChatGPT

输入输出样例
输入 #1复制

1
103000509
002109400
000704000
300502006
060000050
700803004
000401000
009205800
804000107
输出 #1复制

143628579
572139468
986754231
391542786
468917352
725863914
237481695
619275843
854396127
附件下载
validator.cpp
1.94KB """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
t = int(input())

for _ in range(t):
    a = []
    for _ in range(9):
        new = list(input().decode().strip())
        a.append(new)
    initial_row = [(1<<9) - 1] * 9
    initial_column = [(1<<9) - 1]*9
    initial_matrix = [(1<<9) - 1]*9
    for i in range(9):
        for j in range(9):
            if(a[i][j] == "0"):
                continue
            target = int(a[i][j])
            row_index = i
            column_index = j
            matrix_index = i//3*3 + j//3
            initial_row[row_index] ^= 1<<(target-1)
            initial_column[column_index] ^= 1<<(target - 1)
            initial_matrix[matrix_index] ^= 1<<(target - 1)

    #现在要填入的数字，横行掩码，纵列掩码，九宫格掩码
    def dfs(index,row,column,matrix):
        if(index == 81):
            for r in a:
                print(*r,sep = "")
            return True
        i,j = divmod(index,9)
        if a[i][j] != '0':
            return dfs(index+1,row,column,matrix)
        row_index = i
        column_index = j
        matrix_index = i//3*3 + j//3
        available = row[i] & column[j] & matrix[matrix_index]
        while(available):
            lowbit = available&(-available)
            number = lowbit.bit_length()
            a[i][j] = str(number)
            row[row_index] ^= 1<<(number-1)
            column[column_index] ^= 1<<(number - 1)
            matrix[matrix_index] ^= 1<<(number - 1)
            if dfs(index+1,row,column,matrix):
                return True
            a[i][j] = "0"
            row[row_index] ^= 1<<(number-1)
            column[column_index] ^= 1<<(number - 1)
            matrix[matrix_index] ^= 1<<(number - 1)
            available^= lowbit
        return False
    dfs(0,initial_row,initial_column,initial_matrix)

