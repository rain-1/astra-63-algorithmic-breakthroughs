// Scan all binary maps in the indicated dimensions by min-plus XOR convolution
#include <bits/stdc++.h>
using namespace std;
using u=unsigned;
struct S{vector<int> xs; int price;};
vector<S> bank(int d){
 vector<S> opt; int c=0;for(int j=0;j<d;++j)c|=1<<(1<<j);
 set<int> seen{c};vector<int> q{c};
 for(int l=0;l<(int)q.size();l++){int a=q[l];S s;s.price=__builtin_popcount(a)-d;
  for(int i=1;i<1<<d;i++)if(a>>i&1){
   s.xs.push_back(i);
   for(int j=1;j<i;j++)if(a>>j&1){int b=a|1<<(i^j);if(seen.insert(b).second)q.push_back(b);}
  }
  opt.push_back(s);
 }
 return opt;
}
int main(int argc,char**argv){
 if(argc!=4)return 1;
 string shape=string(argv[1])+argv[2]+argv[3];
 if(shape!="222"&&shape!="223"&&shape!="224"&&shape!="233")return 1;
 int a=atoi(argv[1]),b=atoi(argv[2]),c=atoi(argv[3]), n=a*b*c, cap=n, N=1<<n;
 auto A=bank(a),B=bank(b),C=bank(c);cerr<<A.size()<<" "<<B.size()<<" "<<C.size()<<endl;
 vector<vector<unsigned char>> answer(cap+1,vector<unsigned char>(N,255));
 vector<unsigned char> d(N);
 for(auto& s:A) for(auto& t:B) for(auto& v:C){
  int price=s.price+t.price+v.price;
  fill(d.begin(),d.end(),100);d[0]=0;
  for(int i:s.xs)for(int j:t.xs)for(int k:v.xs){
   int g=0;
   for(int p=0;p<a;p++)if(i>>p&1)for(int z=0;z<b;z++)if(j>>z&1)g|=k<<((p*b+z)*c);
   // in-place relaxation of each undirected matching
   for(int m=0;m<N;m++)d[m]=min<int>(d[m],d[m^g]+1);
  }
  for(int m=0;m<N;m++)assert(d[m]<=cap);
  for(int m=0;m<N;m++)answer[d[m]][m]=min<int>(answer[d[m]][m],price+d[m]);
 }
 ofstream out("scan"+to_string(a)+to_string(b)+to_string(c)+".bin",ios::binary);
 for(auto &row:answer)out.write((char*)row.data(),N);
}
