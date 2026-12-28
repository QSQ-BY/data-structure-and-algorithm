//广义表表示法进行序列化
/* 空树：（）
单一节点：A or A（）
表示父子关系：A（B，） or A（B) ->根节点是A，仅有一个左子树B
父节点（左子树节点，右子树节点）
A（B，C）  -> A的左子树是B右子树是C */

//问题1：二叉树->广义表
//问题2：广义表->二叉树
/* #include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define KEY(n) (n?n->data:-1)

//二叉树转广义表的过程
typedef struct node{
    int data;
    struct node* lchild;
    struct node* rchild;
}node;

node* get_new_node(int data){
    node* p = (node*)malloc(sizeof(node));
    p->data = data;
    p->lchild = nullptr;
    p->rchild = nullptr;
    return p;
}

//将某个节点随机插入二叉树中的某个位置
node* insert(node* root,int data){
    if(root == nullptr) return get_new_node(data);
    if(rand()%2){
        root->lchild = insert(root->lchild,data);
    }else{
        root->rchild = insert(root->rchild,data);
    }
    return root;
}

//随机生成一个拥有n个节点的二叉树
node* get_random_binary_tree(int n){
    node* root = nullptr;
    for(int i =0;i<n;i++){
        root = insert(root,rand()%100);
    }
    return root;
}

void clear(node* root){
    if(root == nullptr) return;
    clear(root->lchild);
    clear(root->rchild);
    free(root);
    return;
}
char buff[10000];
int len = 0;


//二叉树转广义表
void __serialize(node* root){
    //类似于前序遍历
    if(root == nullptr) return;
    //先输出根节点的信息
    len += sprintf(buff + len,"%d", root->data);
    if(root->lchild == nullptr and root->rchild == nullptr) return;
    len += sprintf(buff + len,"(");

    __serialize(root->lchild);
    if(root->rchild) len+=sprintf(buff+len,",");
    __serialize(root->rchild);
    len += sprintf(buff+len,")");
    return;
}

void serialize(node* root){
    memset(buff,0,sizeof(buff));
    len = 0;
    __serialize(root);
    return;
}

void print(node* root){
    printf("%d(%d,%d)\n",KEY(root),KEY(root->lchild),KEY(root->rchild));
    return;
}

void output(node* root ){
    if(root == nullptr) return;
    print(root);
    output(root->lchild);
    output(root->rchild);
    return;
}

//广义表转二叉树
思路分析:
要想恢复整个树，要先恢复左子树，再恢复右子树
具有完全包含关系
遇到左括号先把根节点压入到栈中，把根节点悬挂起来
处理到逗号的时候，接下来就要处理右子树的部分
接下来遇到右括号，栈顶元素出栈 */
/* 1.遇到关键字->生成新的节点
2.如果遇到左括号->把刚刚新生成的节点压入到栈中,标记设置成左子树
3.遇到逗号->打上一个标记(标记当前处理的是左子树还是右子树),标记当前位置应该处理的是右子树
4.遇到右括号->将栈顶元素出栈
5.每次生成一个新的节点->根据标记设置栈顶元素的左右子树 */
/* node* deserialize(char* buff, int n){
    node** stack = (node**)malloc(sizeof(node*)*(n > 0 ? n : 1));
    int top = -1;
    int flag = 0;
    node* root = nullptr;//用于记录我们最后一个被弹栈的节点（即根节点）是谁
    node* p = nullptr;//永远指向最后一个生成的节点
    int scode = 0;//状态码
    for(int i = 0;i<n;i++){
        switch(scode) {
            case 0:{
                //状态码0用于做状态分发
                if(buff[i]>='0' and buff[i]<='9') scode=1;//根据关键字生成新的节点
                else if(buff[i] == '(') scode = 2;//压栈
                else if(buff[i] == ')') scode = 3;//弹栈
                else if(buff[i] == ',') scode = 4;//更改左右括号标记（flag）
                i--;//抵消循环的推进

            }break;
            case 1:{
                int cur_number = 0;
                while(buff[i]<='9' and buff[i]>='0'){
                    cur_number = cur_number*10 + buff[i] - '0';
                    i++;//推进到下一位
                }
                i--;//再把i回退一步，抵消外层循环的i++
                p = get_new_node(cur_number);
                if(root == nullptr) root = p;
                if(top>=0 and flag == 0) stack[top]->lchild = p;
                if(top>=0 and flag == 1) stack[top]->rchild = p;
                scode = 0;//每次处理完任务之后都要重新分发任务
            }break;
            case 2:{
                top++;
                stack[top] = p;
                flag = 0;
                scode = 0;
            }break;
            case 3:{
                root = stack[top];
                top--;
                scode = 0;
            }break;
            case 4:{
                flag = 1;
                scode = 0;
            }break;
        }
    }
    free(stack);
    return root;
}


//测试代码
void test01(){
    node* root = get_random_binary_tree(10);
    output(root);//输出树的相关信息
    serialize(root);
    printf("%s\n",buff);

    node* new_root = deserialize(buff,len);
    output(new_root);
    clear(root);
    clear(new_root);
}

int main(void){
    srand(time(0));
    test01();
    system("pause");
    return 0;
} */


#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <ctype.h>
#include <errno.h>
#include <limits.h>
typedef struct node{
    int data;
    struct node* lchild;
    struct node* rchild;
}node;

node* get_new_node(int data){
    node* p = (node*)malloc(sizeof(node));
    if(p == nullptr) return nullptr;
    p->lchild = nullptr;
    p->rchild = nullptr;
    p->data = data;
    return p;
}

node* insert(node* root,int data){
    if(root == nullptr) return get_new_node(data);
    if(rand()%2){
        root->lchild = insert(root->lchild,data);
    }else{
        root->rchild = insert(root->rchild,data);
    }
    return root;
}


node* get_random_binary_tree(int n){
    node* root = nullptr;
    for(int i=0;i<n;i++){
        root = insert(root,rand()%100);
    }
    return root;
}


void clear(node* root){
    if(root == nullptr) return;
    clear(root->lchild);
    clear(root->rchild);
    free(root);
    return;
}

//二叉树转广义表；结果保存在 buff，失败时清空结果并设置 errno。
char buff[10000] = {0};
int len = 0;
bool append_char(char ch){
    if(static_cast<size_t>(len) + 1 >= sizeof(buff)) return false;
    buff[len++] = ch;
    buff[len] = '\0';
    return true;
}

bool __serialize(node* root){
    if(root == nullptr) return true;
    size_t remaining = sizeof(buff) - len;
    int written = snprintf(buff + len,remaining,"%d",root->data);
    if(written < 0 or static_cast<size_t>(written) >= remaining) return false;
    len += written;
    if(root->lchild == nullptr and root->rchild == nullptr) return true;
    return append_char('(') and __serialize(root->lchild) and
        append_char(',') and __serialize(root->rchild) and append_char(')');
}

bool serialize(node* root){
    buff[0] = '\0';
    len = 0;
    errno = 0;
    if(root == nullptr){
        strcpy(buff,"()");
        len = 2;
        return true;
    }
    if(__serialize(root)) return true;
    buff[0] = '\0';
    len = 0;
    errno = ENOSPC;
    return false;
}

void print(node* root){
    if(root == nullptr) return;
    int left_data = -1;
    int right_data = -1;
    printf("%d\n",root->data);
    if(root->lchild) left_data = root->lchild->data;
    if(root->rchild) right_data = root->rchild->data;
    printf("(%d,%d)\n",left_data,right_data);
    print(root->lchild);
    print(root->rchild);
    return;
}

//广义表转二叉树：扫描数字、括号和逗号，使用栈保存每层父节点。
//side：0 等待左孩子，1 左孩子已完成，2 等待右孩子，3 右孩子已完成。
//成功时 errno 为 0（空树也返回 nullptr）；失败时释放整棵树并设置 errno。
node* deserialize(const char* text){
    errno = 0;
    if(text == nullptr){
        errno = EINVAL;
        return nullptr;
    }
    while(isspace(static_cast<unsigned char>(*text))) text++;
    if(*text == '\0') return nullptr; //兼容旧的空树表示
    if(*text == '('){
        const char* end = text + 1;
        while(isspace(static_cast<unsigned char>(*end))) end++;
        if(*end == ')'){
            end++;
            while(isspace(static_cast<unsigned char>(*end))) end++;
            if(*end == '\0') return nullptr;
        }
        errno = EINVAL;
        return nullptr;
    }
    struct frame{node* parent; int side;};
    size_t count = strlen(text);
    if(count > static_cast<size_t>(-1) / sizeof(frame)){
        errno = ENOMEM;
        return nullptr;
    }
    frame* stack = (frame*)malloc(sizeof(frame) * count);
    if(stack == nullptr){
        errno = ENOMEM;
        return nullptr;
    }
    size_t top = 0;
    node* root = nullptr;
    node* p = nullptr;
    bool expect_node = true;
    bool can_open = false;
    int error = EINVAL;
    for(size_t i = 0;text[i];){
        char ch = text[i];
        if(isspace(static_cast<unsigned char>(ch))){i++; continue;}
        if((ch >= '0' and ch <= '9') or ch == '-' or ch == '+'){
            if(!expect_node) goto invalid;
            bool negative = ch == '-';
            if(ch == '-' or ch == '+') i++;
            if(text[i] < '0' or text[i] > '9') goto invalid;
            //以负数累积，避免 INT_MIN 的绝对值无法用 int 表示。
            int number = 0;
            int limit = negative ? INT_MIN : -INT_MAX;
            while(text[i] >= '0' and text[i] <= '9'){
                int digit = text[i] - '0';
                if(number < limit / 10 or
                   (number == limit / 10 and digit > -(limit % 10))){
                    error = ERANGE;
                    goto invalid;
                }
                number = number * 10 - digit;
                i++;
            }
            p = get_new_node(negative ? number : -number);
            if(p == nullptr){error = ENOMEM; goto invalid;}
            if(top == 0) root = p;
            else if(stack[top - 1].side == 0){
                stack[top - 1].parent->lchild = p;
                stack[top - 1].side = 1;
            }else{
                stack[top - 1].parent->rchild = p;
                stack[top - 1].side = 3;
            }
            expect_node = false;
            can_open = true;
            continue;
        }
        switch(ch){
            case '(':
                if(!can_open) goto invalid;
                stack[top++] = {p,0};
                expect_node = true;
                can_open = false;
                break;
            case ',':
                if(top == 0 or stack[top - 1].side >= 2) goto invalid;
                stack[top - 1].side = 2;
                expect_node = true;
                can_open = false;
                break;
            case ')':
                if(top == 0) goto invalid;
                p = stack[--top].parent;
                expect_node = false;
                can_open = false;
                break;
            default:
                goto invalid;
        }
        i++;
    }
    if(top != 0 or root == nullptr) goto invalid;
    free(stack);
    errno = 0;
    return root;
invalid:
    clear(root);
    free(stack);
    errno = error;
    return nullptr;
}

void test01(){
    node* root = get_random_binary_tree(10);
    if(!serialize(root)){
        perror("serialize");
        clear(root);
        return;
    }
    print(root);
    printf("%s\n",buff);
    node* new_root = nullptr;
    new_root = deserialize(buff);
    if(errno != 0) perror("deserialize");
    print(new_root);
    clear(root);
    clear(new_root);
    return;
}
int main(void){
    srand(time(0));
    test01();
    system("pause");
    return 0;
}
