#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <vector>
#define MAX_NODE 10
typedef struct node{
    int data;
    //struct node* next[2];
    struct node *lchild,*rchild;
}node;

node* get_new_node(int data){
    node* p = (node*)malloc(sizeof(node));
    p->data = data;
    p->lchild = nullptr;
    p->rchild = nullptr;
    return p;
}

node* insert(node* root,int data){
    if(root == nullptr) return get_new_node(data);
    if(rand()%2 == 1) root->lchild = insert(root->lchild,data);
    else root->rchild = insert(root->rchild,data);
    return root;
}

//广度优先搜索（层序遍历）
void bfs(node* root){
    if(root==nullptr) return;
    std::vector<node*> queue;
    int head,tail;
    head = tail=0;
    queue.push_back(root);
    tail++;
    while(head<tail){
        node* cur_node = queue[head];
        printf("\nnode:%d\n",cur_node->data);
        if(cur_node->lchild) {
            queue.push_back(cur_node->lchild); tail++;
            printf("\t%d->%d\n(left)",cur_node->data,cur_node->lchild->data);
        }
        if(cur_node->rchild) {
            queue.push_back(cur_node->rchild); tail++;
            printf("\t%d->%d\n(right)",cur_node->data,cur_node->rchild->data);
        }
        head++;
    }
    return ;
}

//深度优先遍历
int tot=0;
void dfs(node* root,bool first = true){
    if(first) tot = 0;
    if(root == nullptr) return;
    int start,end;
    tot++;
    start = tot;
    if(root->lchild) dfs(root->lchild,false);
    if(root->rchild) dfs(root->rchild,false);
    tot++;
    end = tot;
    printf("%d:[%d,%d]\n",root->data,start,end);
    return;
}

void clear(node* root){
    if(root == nullptr) return;
    //递归函数
    clear(root->lchild);
    clear(root->rchild);
    free(root);
    return ;
}

void test01(){
    srand(time(0));
    node* root = nullptr;
    for(int i=0;i<MAX_NODE;i++){
        root = insert(root,rand()%100);
    }
    bfs(root);
    printf("\n\n\n");
    dfs(root);
    clear(root);
}
int main(void){
    test01();
    system("pause");
    return 0;
}
