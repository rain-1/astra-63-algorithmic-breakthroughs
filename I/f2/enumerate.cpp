// Exhaust all rank-7 bilinear decompositions of 2x2 MM over GF(2).
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
using namespace std;
int main(){
    // Flatten a_i*b_j to bit 4*i+j. Outputs have disjoint supports.
    int out[4];
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)
        out[2*i+j]=(1<<(8*i+j))|(1<<(8*i+4+2+j));
    auto mod=[&](int x){
        for(int v:out) if(x & (v&-v)) x^=v;
        return x;
    };
    vector<vector<int>> bucket(65536);
    vector<int> keys;
    for(int u=1;u<16;u++)for(int v=1;v<16;v++){
        int m=0;
        for(int i=0;i<4;i++) if(u>>i&1) m|=v<<(4*i);
        int q=mod(m);
        if(bucket[q].empty())keys.push_back(q);
        bucket[q].push_back(m);
    }
    sort(keys.begin(),keys.end());
    long spaces=0,rich=0,solutions=0;
    for(int a:keys)for(int b:keys)if(b>a)
    for(int c:keys)if(c>b && c!= (a^b)){
        int span[]={a,b,a^b,c,a^c,b^c,a^b^c};
        // Canonical greedy basis among represented quotient elements.
        bool ok=true;
        for(int x:span) if(!bucket[x].empty() && (x<a || (x!=a && x<b) || (x!=a && x!=b && x!=(a^b) && x<c)))ok=false;
        if(!ok)continue;
        spaces++;
        vector<int> candidates;
        for(int x:span)for(int m:bucket[x])candidates.push_back(m);
        if(candidates.size()<7)continue;
        rich++;
        // Each independent set of seven in this preimage spans it.
        array<int,7> chosen{};
        auto dfs=[&](auto& self,int start,int k,array<int,16> basis)->void{
            if(k==7){
                for(int m:chosen)cout<<m<<' ';
                cout<<'\n'; solutions++;return;
            }
            for(int i=start;i+7-k<=(int)candidates.size();i++){
                int m=candidates[i],r=m;
                while(r){
                    int p=__builtin_ctz(r);
                    if(!basis[p]){
                        auto next=basis;next[p]=r;chosen[k]=m;
                        self(self,i+1,k+1,next);break;
                    }
                    r^=basis[p];
                }
            }
        };
        dfs(dfs,0,0,{});
    }
    cerr<<keys.size()<<" quotient labels, "<<spaces<<" subspaces, "<<rich<<" with >=7 candidates, "<<solutions<<" solutions\n";
}
