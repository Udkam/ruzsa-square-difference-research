// Rank-compatible low-word replacements with the unaffected low widths frozen.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <map>
#include <numeric>
#include <queue>
#include <vector>

using I = long long;
struct Word { int x,y; I w; };
struct Layout {
    int n, np, nq, p, q;
    I length;
    std::vector<char> a,b;
    std::vector<Word> word;
    std::vector<std::vector<int>> out;
    std::vector<int> degree;
    static std::vector<char> accept(int p,int n) {
        std::vector<char> qr(p),result(n);result[0]=1;
        for(int i=1;i<p;++i)qr[i*i%p]=1;
        for(int i=1;i<n;++i){int j=i;while(j%p==0)j/=p;result[i]=qr[j%p];}
        return result;
    }
    bool edge(Word u,Word v) const {
        return a[(np+v.x-u.x)%np] && b[(nq+v.y-u.y)%nq];
    }
    // Keep the removed vertex as a zero-width precedence constraint among old vertices.
    // For j replacement words visited on a path, store its largest old-width sum.
    std::pair<double,I> trial(int removed,const std::vector<Word>& extra) const {
        int k=extra.size();
        std::vector<int> deg=degree;
        deg.resize(n+k);
        std::vector<std::vector<int>> more(n+k);
        auto arc=[&](int i,int j){more[i].push_back(j);++deg[j];};
        for(int u=0;u<k;++u){
            for(int i=0;i<n;++i)if(i!=removed){
                if(edge(word[i],extra[u]))arc(i,n+u);
                if(edge(extra[u],word[i]))arc(n+u,i);
            }
            for(int v=0;v<k;++v)if(v!=u && edge(extra[u],extra[v]))arc(n+u,n+v);
        }
        constexpr I absent=-1;
        std::vector<std::array<I,4>> path(n+k);
        std::queue<int> queue;
        for(int i=0;i<n+k;++i){
            path[i].fill(absent);path[i][0]=0;
            if(deg[i]==0)queue.push(i);
        }
        std::array<I,4> peak;peak.fill(absent);
        int seen=0;
        while(!queue.empty()){
            int i=queue.front();queue.pop();++seen;
            auto value=path[i];
            if(i<n){
                I count=i==removed?0:word[i].w;
                for(int j=0;j<=k;++j)if(value[j]!=absent)value[j]+=count;
            } else {
                for(int j=k;j>0;--j)value[j]=value[j-1];
                value[0]=absent;
            }
            for(int j=0;j<=k;j++)peak[j]=std::max(peak[j],value[j]);
            auto send=[&](int v){
                for(int j=0;j<=k;j++)path[v][j]=std::max(path[v][j],value[j]);
                if(--deg[v]==0)queue.push(v);
            };
            if(i<n)for(int v:out[i])send(v);
            for(int v:more[i])send(v);
        }
        if(seen!=n+k)return {0,0};
        I w=length;
        for(int j=1;j<=k;j++)if(peak[j]>=0)w=std::min(w,(length-peak[j])/j);
        if(w<=0)return {0,0};
        const double f=.06811505925836;
        return {k*std::pow(double(w)/length,f)-std::pow(double(word[removed].w)/length,f),w};
    }
};
int main(int argc,char**argv){
    if(argc!=5)return 2;
    std::ifstream base(argv[1]),cover(argv[2]),changes(argv[3]);std::ofstream result(argv[4]);
    if(!base||!cover||!changes||!result)return 2;
    Layout g;int e,f;I den;
    base>>g.p>>g.q>>e>>f>>g.n>>den;
    g.np=g.nq=1;while(e--)g.np*=g.p;while(f--)g.nq*=g.q;
    g.a=g.accept(g.p,g.np);g.b=g.accept(g.q,g.nq);
    g.length=0;
    for(int i=0;i<g.n;i++){int x,y;I l,r;base>>x>>y>>l>>r;g.length=std::max(g.length,r);g.word.push_back({x,y,r-l});}
    g.degree.resize(g.n);g.out.resize(g.n);
    for(int i,j;cover>>i>>j;){g.out[i].push_back(j);++g.degree[j];}
    std::map<int,std::vector<Word>> groups;
    for(int x,y,v,l,r;changes>>x>>y>>v>>l>>r;)groups[v].push_back({x,y,0});
    int hits=0;
    for(auto& [v,choices]:groups){
        if(v<0||choices.size()>3)return 3;
        for(int mask=1;mask<(1<<int(choices.size()));++mask){
            std::vector<Word> extra;
            for(int i=0;i<int(choices.size());i++)if(mask>>i&1)extra.push_back(choices[i]);
            auto [gain,w]=g.trial(v,extra);
            if(gain<=0)continue;
            ++hits;
            result<<std::setprecision(12)<<gain<<' '<<v<<' '<<w;
            for(auto c:extra)result<<' '<<c.x<<' '<<c.y;
            result<<'\n';
        }
    }
    std::cout<<"positive substitutions "<<hits<<" among "<<groups.size()<<" groups\n";
}
