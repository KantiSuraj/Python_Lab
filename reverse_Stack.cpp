
#include<bits/stdc++.h>
using namespace std;


void insert_at_bottom(stack<int>&st,int top){
    if(st.empty()){
        st.push(top);
        return;
    }
    int x = st.top();
    st.pop();

    insert_at_bottom(st,top);

    st.push(x);
}
void reverse_stack(stack<int>&st){
    if(st.empty()){
        return;
    }
    int top = st.top();
    st.pop();

    reverse_stack(st);

    insert_at_bottom(st,top);
    
}

int main(){
    stack<int>st;
    st.push(4);
    st.push(3);
    st.push(2);
    st.push(1);
    reverse_stack(st);
    while (!st.empty()) {
        cout << st.top() << " ";
        st.pop();
    }
    return 0;
}