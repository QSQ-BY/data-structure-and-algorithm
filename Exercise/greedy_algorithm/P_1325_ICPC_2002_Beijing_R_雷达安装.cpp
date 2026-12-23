/* 题目描述
假设海岸线是一条无限延伸的直线。它的一侧是陆地，另一侧是海洋。每一座小岛是在海面上的一个点。雷达必须安装在陆地上（包括海岸线），并且每个雷达都有相同的扫描范围 d。你的任务是建立尽量少的雷达站，使所有小岛都在扫描范围之内。

数据使用笛卡尔坐标系，定义海岸线为 x 轴。在 x 轴上方为海洋，下方为陆地。

输入格式
第一行包括 2 个整数 n 和 d，n 是岛屿数目，d 是雷达扫描范围。

接下来 n 行，每行两个整数，为岛屿坐标。

输出格式
一个整数表示最少需要的雷达数目，若不可能覆盖所有岛屿，输出 -1。

输入输出样例
输入 #1复制

3 2
1 2
-3 1
2 1
输出 #1复制

2
说明/提示
样例 1 解释


数据范围
对于全部数据，n≤1000，d≤2×10 
4
 ，∣x 
i
​
 ∣≤2×10 
6
 ，0≤y 
i
​
 ≤2×10 
4
 。 */
#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>
#include <cmath>
using namespace std;
typedef pair<double,double> PII;
int n;
double d;
vector<PII> arr;

bool cmp(const PII &a, const PII &b) {
    return a.second < b.second;
}
int main(void){
    cin>>n>>d;
    for(int i=0;i<n;i++){
        double x;
        double y;
        cin>>x>>y;
        if(y>d){
            cout<<-1<<endl;
            return 0;
        }
        double left = x - sqrt(d*d - y*y);
        double right = x+ sqrt(d*d - y*y);
        arr.push_back(PII(left,right));
    }
    sort(arr.begin(),arr.end(),cmp);
    int ans = 1;
    double pos = arr[0].second;
    for(int i=0;i<n;i++){
        if(pos < arr[i].first){
            ans++;
            pos = arr[i].second;
        }
    }
    cout<<ans<<endl;
    //system("pause");
    return 0;
}
