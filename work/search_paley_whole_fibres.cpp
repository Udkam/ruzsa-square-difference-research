// Exact replacement of a whole Paley fibre against the other fixed fibres.
#include <algorithm>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <random>
#include <sstream>
#include <vector>
using namespace std;
using M=__uint128_t;
int fst(M a){return (uint64_t)a?__builtin_ctzll(uint64_t(a)):64+__builtin_ctzll(uint64_t(a>>64));}
int sizeM(M a){return __builtin_popcountll(uint64_t(a))+__builtin_popcountll(uint64_t(a>>64));}
int main(int argc,char**argv){
    int p=atoi(argv[1]),q=atoi(argv[2]),target=atoi(argv[3]),tm=atoi(argv[4]),a_p=atoi(argv[7]);mt19937 rng(atoi(argv[5]));
    istringstream fs(argv[6]),seed(argv[8]);vector<int>Y,S,B;int x;while(fs>>x)Y.push_back(x);while(seed>>x)S.push_back(x);
    int n=p*Y.size();vector<char>rp(p),rq(q);for(int i=0;i<p;i++)rp[i*i%p]=true;for(int i=0;i<q;i++)rq[i*i%q]=true;
    vector<vector<char>> G(n,vector<char>(n));
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)G[i][j]=i!=j && rp[(i%p+p-j%p)%p]&&rq[(Y[i/p]+q-Y[j/p])%q];
    auto start=chrono::steady_clock::now();int stagnant=0;
    for(int it=0;chrono::duration<double>(chrono::steady_clock::now()-start).count()<tm;it++){
        if(S.size()>B.size()){B=S;cout<<it<<" "<<B.size()<<":";for(int i:B)cout<<" "<<i;cout<<endl;if((int)B.size()>=target)return 0;}
        if(stagnant>3+rng()%10){
            if(rng()%4)S=B;int ratio=15+rng()%48;
            S.erase(remove_if(S.begin(),S.end(),[&](auto){return rng()%100<ratio;}),S.end());stagnant=0;
        }
        int group=rng()%Y.size();vector<int>keep;for(int i:S)if(i/p!=group)keep.push_back(i);int K=keep.size();
        vector<M>reach(K);
        for(int i=K-1;i>=0;i--){
            M r=M(1)<<i;
            for(int j=i+1;j<K;j++)if(G[keep[i]][keep[j]])r|=reach[j];
            reach[i]=r;
        }
        vector<M>out(p),inc(p);vector<int>label;
        for(int z=0;z<p;z++){int v=z+p*group;for(int j=0;j<K;j++){if(G[v][keep[j]])out[z]|=reach[j];if(G[keep[j]][v])inc[z]|=M(1)<<j;}
            if(!(out[z]&inc[z]))label.push_back(z);}
        shuffle(label.begin(),label.end(),rng);int k=label.size();vector<M>succ(k);
        for(int i=0;i<k;i++)for(int j=0;j<k;j++)if(i!=j && !G[group*p+label[j]][group*p+label[i]] && !(out[label[j]]&inc[label[i]]))succ[i]|=M(1)<<j;
        vector<int> chosen;
        auto dfs=[&](auto&& self,M avail,int left)->bool{
            if(!left)return true;if(sizeM(avail)<left)return false;
            for(M m=avail;m;m&=m-1){int ix=fst(m);chosen.push_back(label[ix]+group*p);
                if(self(self,avail&succ[ix],left-1))return true;chosen.pop_back();}
            return false;
        };
        for(int tgt=min(k,a_p);tgt>0;tgt--)if(dfs(dfs,(M(1)<<k)-1,tgt))break;
        keep.insert(keep.end(),chosen.begin(),chosen.end());
        if(keep.size()<=S.size())stagnant++;else stagnant=0;
        vector<int>deg(keep.size());for(int i=0;i<(int)keep.size();i++)for(int j=0;j<(int)keep.size();j++)deg[j]+=G[keep[i]][keep[j]];
        S.clear();while(S.size()<keep.size()){int j=0;while(j<(int)keep.size()&&deg[j]!=0)j++;
            if(j==(int)keep.size())abort();S.push_back(keep[j]);deg[j]=-1;for(int a=0;a<(int)keep.size();a++)deg[a]-=G[keep[j]][keep[a]];}
    }cout<<"finished"<<endl;
}
