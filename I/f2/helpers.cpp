// Find a minimum-XOR program for a set of 16-bit linear forms.
// Every target not already an input costs one gate. Search for extra gates.
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;
bool have[65536], target[65536];
int seen[4][65536],stamp;
vector<int> wires,goals,answer;
void undo(int n){while((int)wires.size()>n){have[wires.back()]=false;wires.pop_back();}}
void add(int x){wires.push_back(x);have[x]=true;}
bool dfs(int depth){
    for(int i=0;i<(int)wires.size();i++)for(int j=0;j<i;j++){
        int x=wires[i]^wires[j];
        if(target[x] && !have[x])add(x);
    }
    vector<int> left;
    for(int x:goals)if(!have[x])left.push_back(x);
    if(left.empty())return true;
    if(!depth)return false;
    int mark=++stamp, n=wires.size();
    vector<int> candidates;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++){
        int h=wires[i]^wires[j];
        if(have[h] || seen[depth][h]==mark)continue;
        seen[depth][h]=mark;
        bool useful=false;
        for(int t:left)if(have[t^h]){useful=true;break;}
        if(depth==1&&!useful)continue;
        if(useful)candidates.push_back(h);
    }
    auto test=[&](int h){
        add(h);answer.push_back(h);
        if(dfs(depth-1))return true;
        answer.pop_back();undo(n);return false;
    };
    for(int h:candidates)if(test(h))return true;
    if(depth>=2)for(int i=0;i<n;i++)for(int j=0;j<i;j++){
        int h=wires[i]^wires[j];
        if(seen[depth][h]!=mark)continue;
        seen[depth][h]=0;
        bool useful=false;
        for(int t:left)if(have[t^h]){useful=true;break;}
        if(!useful&&test(h))return true;
    }
    return false;
}
int main(){
 int m;
 while(cin>>m){
    int limit=m<0?3:2;m=abs(m);goals.resize(m);
    for(int& x:goals){cin>>x;target[x]=true;}
    bool found=false;
    for(int d=0;d<=limit;d++){
        undo(0);for(int i=0;i<16;i++)add(1<<i);
        if(dfs(d)){found=true;break;}
    }
    if(!found)cout<<"-1";
    else {cout<<answer.size();for(int x:answer)cout<<" "<<x;}
    cout<<endl;answer.clear();undo(0);for(int x:goals)target[x]=false;
 }
}
