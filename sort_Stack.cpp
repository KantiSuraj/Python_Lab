#include<bits/stdc++.h>
using namespace std;


void sortedInsert(stack<int>&st,int x){
    if(st.empty() || st.top() <= x){
        st.push(x);
        return;
    }
    int top = st.top();
    st.pop();

    sortedInsert(st,x);
    st.push(top);
}
void sortStack(stack<int>&st){
    if(st.empty()){
        return ;
    }

    int top = st.top();
    st.pop();
    sortStack(st);

    sortedInsert(st,top);

}

int main(){
    stack<int>st;
    st.push(11);
    st.push(-2);
    st.push(2);
    st.push(32);
    st.push(3);
    st.push(-3);
    st.push(41);
    sortStack(st);
    while(!st.empty()){
        cout << st.top() << " ";
        st.pop();
    }
}