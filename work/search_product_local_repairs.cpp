// Largest local repair is computed on the reachability graph after retained labels are contracted.
#include <algorithm>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <random>
#include <sstream>
#include <vector>
using namespace std;
using Mask=__uint128_t;
int first(Mask x){uint64_t lo=x;return lo?__builtin_ctzll(lo):64+__builtin_ctzll(uint64_t(x>>64));}
int sz(Mask x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}
struct Search {
    int p,q,n; mt19937 gen; vector<vector<char>> arc; vector<int> current,best;
    vector<Mask> from,to,internal,reach; vector<int> where;
    Search(int a,int b,int seed):p(a),q(b),n(p*q),gen(seed),arc(n,vector<char>(n)){
        vector<bool> rp(p),rq(q);for(int i=0;i<p;i++)rp[i*i%p]=true;for(int i=0;i<q;i++)rq[i*i%q]=true;
        for(int i=0;i<n;i++)for(int j=0;j<n;j++)arc[i][j]=i!=j && rp[(i%p+p-j%p)%p] && rq[(i/p+q-j/p)%q];
    }
    bool prepare(){
        int k=current.size();from.assign(n,0);to.assign(n,0);internal.assign(k,0);where.assign(n,-1);
        for(int i=0;i<k;i++){int x=current[i];where[x]=i;Mask bit=Mask(1)<<i;
            for(int v=0;v<n;v++){if(arc[v][x])from[v]|=bit;if(arc[x][v])to[v]|=bit;}}
        for(int i=0;i<k;i++){internal[i]=from[current[i]];if(internal[i]&((Mask(1)<<i)-1))return false;}
        return true;
    }
    Mask cover_for(int v){
        int k=current.size();
        vector<int> mate(k,-1);
        Mask left=from[v],right=to[v],matchedLeft=0;
        for(Mask L=left;L;L&=L-1){
            int a=first(L);Mask seen=0;
            auto match=[&](auto&& self,int b)->bool{
                Mask X=reach[b]&right&~seen;
                while(X){int x=first(X);seen|=Mask(1)<<x;
                    if(mate[x]<0 || self(self,mate[x])){mate[x]=b;return true;}X&=~seen;}
                return false;
            };
            if(match(match,a))matchedLeft|=Mask(1)<<a;
        }
        Mask seenL=left&~matchedLeft,seenR=0,queue=seenL;
        while(queue){int a=first(queue);queue&=queue-1;Mask dest=reach[a]&right&~seenR;
            while(dest){int x=first(dest);dest&=dest-1;
                if(mate[x]==a)continue;seenR|=Mask(1)<<x;
                if(mate[x]>=0 && !(seenL&(Mask(1)<<mate[x]))){seenL|=Mask(1)<<mate[x];queue|=Mask(1)<<mate[x];}
            }
        }
        return (left&~seenL)|seenR;
    }
    bool attempt(const Mask D,int increase){
        int k=current.size();Mask live=((Mask(1)<<k)-1)^D;reach.assign(k,0);
        for(int i=k-1;i>=0;i--)if(live>>i&1){
            Mask edges=internal[i]&live,covered=Mask(1)<<i;
            while(edges){int a=first(edges);covered|=reach[a];edges&=~reach[a];}reach[i]=covered;
        }
        vector<int> candidates;vector<Mask> out;
        for(int v=0;v<n;v++)if(where[v]<0 || (D>>where[v]&1)){
            Mask pre=to[v]&live, start=from[v]&live,covered=0;
            while(start){int a=first(start);covered|=reach[a];if(covered&pre)break;start&=~reach[a];}
            if(!(covered&pre)){candidates.push_back(v);out.push_back(covered);}
        }
        int want=sz(D)+increase,m=candidates.size();if(m<want+(increase==0))return false;
        vector<int> order(m);for(int i=0;i<m;i++)order[i]=i;shuffle(order.begin(),order.end(),gen);
        vector<vector<char>> must(m,vector<char>(m));
        for(int i=0;i<m;i++)for(int j=0;j<m;j++)must[i][j]=(arc[candidates[i]][candidates[j]] || (out[i]&to[candidates[j]]));
        vector<int> chosen;
        auto solve=[&](auto&& self,const vector<int>& poss,bool newpoint)->bool {
            if((int)chosen.size()>=want)return newpoint;
            if(poss.size()+chosen.size()<size_t(want))return false;
            for(int v:poss){
                vector<int> future;for(int x:poss)if(x!=v && !must[x][v])future.push_back(x);
                chosen.push_back(v);
                if(self(self,future,newpoint||where[candidates[v]]<0))return true;
                chosen.pop_back();
            }
            return false;
        };
        if(!solve(solve,order,false))return false;
        vector<int> members;for(int i=0;i<k;i++)if(live>>i&1)members.push_back(current[i]);
        for(auto v:chosen)members.push_back(candidates[v]);
        vector<int> degree(members.size());for(int i=0;i<(int)members.size();i++)for(int j=0;j<(int)members.size();j++)
            degree[j]+=arc[members[i]][members[j]];
        current.clear();
        while(current.size()<members.size()){
            int v=0;while(v<(int)members.size() && degree[v]!=0)v++;
            if(v==(int)members.size())abort();degree[v]=-1;current.push_back(members[v]);
            for(int j=0;j<(int)members.size();j++)degree[j]-=arc[members[v]][members[j]];
        }return true;
    }
    void run(int seconds,int goal){
        best=current;if(!prepare())abort();int step=0,changes=0;
        auto start=chrono::steady_clock::now();
        while(chrono::duration<double>(chrono::steady_clock::now()-start).count()<seconds){
            int k=current.size();int drop=step%14==0?1:step%5==0?2:3+(gen()%6);Mask D=0;
            if(step%7!=0){
                reach.assign(k,0);
                for(int i=k-1;i>=0;i--){Mask r=Mask(1)<<i,left=internal[i];while(left){int a=first(left);r|=reach[a];left&=~reach[a];}reach[i]=r;}
                int savings=200;
                for(int j=0;j<12;j++){
                    int v=gen()%n;if(where[v]>=0)continue;
                    Mask dc=cover_for(v); if(sz(dc)<savings){savings=sz(dc);D=dc;}
                }
                if(sz(D)>6){D=0;}else drop=min(7,sz(D)+int(gen()%4));
            }
            while(sz(D)<drop)D|=Mask(1)<<(gen()%k);
            if(attempt(D,1)){
                if(current.size()>best.size()){
                    best=current;cout<<"best "<<best.size()<<" after "<<step<<" checks:";
                    for(int x:best)cout<<" "<<x;cout<<endl;
                    if((int)best.size()>=goal)return;
                }
                prepare();changes++;
            }else if(step%5==0 && attempt(D,0)){prepare();changes++;}
            if(step%800==799 && (gen()%4==0)){current=best;prepare();}
            step++;
        }cout<<"checks "<<step<<" alternative configurations "<<changes<<endl;
    }
};
int main(int argc,char** argv){
    if(argc<7)return 2;Search s(atoi(argv[1]),atoi(argv[2]),atoi(argv[5]));
    istringstream in(argv[6]);int x;while(in>>x)s.current.push_back(x);
    s.run(atoi(argv[4]),atoi(argv[3]));
}
