// Search literal insertions and single deletions in a CRT low-word schedule.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>

using Mask=std::uint64_t;
using I64=std::int64_t;
struct Point {int x,y; I64 lo,hi;};
struct Tables {
    int n1,n2,blocks;
    std::vector<Mask> a,b;
    std::vector<int> order;
};
int power(int p,int e){int v=1;while(e--)v*=p;return v;}
std::vector<unsigned char> local(int p,int n) {
    std::vector<unsigned char> qr(p,0), ok(n,0);
    for(int j=1;j<p;j++) qr[j*j%p]=1;
    ok[0]=1;
    for(int z=1;z<n;z++){int u=z;while(u%p==0)u/=p;ok[z]=qr[u%p];}
    return ok;
}
void fill(std::vector<Mask>& target,int p,int n,int blocks,
          const std::vector<int>& words,bool pred){
    auto ok=local(p,n);
    for(int v=0;v<n;v++){
        Mask* dest=target.data()+std::size_t(v)*blocks;
        for(int j=0;j<(int)words.size();j++){
            int z=pred?v-words[j]:words[j]-v;
            if(z<0)z+=n;
            if(ok[z]) dest[j/64]|=Mask(1)<<(j%64);
        }
    }
}
Tables tables(int p,int q,int n1,int n2,const std::vector<Point>& pts,bool pred){
    int n=pts.size(), blocks=(n+63)/64;
    Tables t{n1,n2,blocks,std::vector<Mask>(std::size_t(n1)*blocks),
             std::vector<Mask>(std::size_t(n2)*blocks),std::vector<int>(n)};
    std::iota(t.order.begin(),t.order.end(),0);
    std::stable_sort(t.order.begin(),t.order.end(),[&](int a,int b){
        return pred ? pts[a].hi>pts[b].hi : pts[a].lo<pts[b].lo;
    });
    std::vector<int> xs,ys;
    for(int i:t.order){xs.push_back(pts[i].x);ys.push_back(pts[i].y);}
    fill(t.a,p,n1,blocks,xs,pred);fill(t.b,q,n2,blocks,ys,pred);
    return t;
}
std::array<int,2> leaders(const Tables& t,int x,int y){
    const Mask* a=t.a.data()+std::size_t(x)*t.blocks;
    const Mask* b=t.b.data()+std::size_t(y)*t.blocks;
    std::array<int,2> ids={-1,-1};int k=0;
    for(int i=0;i<t.blocks;i++){
        Mask m=a[i]&b[i];
        while(m){
            ids[k++]=t.order[64*i+__builtin_ctzll(m)];
            if(k==2)return ids;
            m&=m-1;
        }
    }
    return ids;
}
int main(int argc,char** argv){
    if(argc!=3)return 2;
    std::ifstream in(argv[1]);std::ofstream out(argv[2]);
    int p,q,e,f,n;I64 den;
    if(!(in>>p>>q>>e>>f>>n>>den) || !out)return 2;
    int n1=power(p,e),n2=power(q,f);
    std::vector<Point> pts(n);
    std::vector<unsigned char> used(std::size_t(n1)*n2);
    for(Point& pt:pts){
        if(!(in>>pt.x>>pt.y>>pt.lo>>pt.hi))return 2;
        used[std::size_t(pt.x)*n2+pt.y]=1;
    }
    auto pre=tables(p,q,n1,n2,pts,true);
    auto suc=tables(p,q,n1,n2,pts,false);
    long long inserted=0, swapped=0;
    for(int y=0;y<n2;y++)for(int x=0;x<n1;x++){
        if(used[std::size_t(x)*n2+y])continue;
        auto left=leaders(pre,x,y),right=leaders(suc,x,y);
        auto gap=[&](int removed){
            int l=left[0]==removed?left[1]:left[0];
            int r=right[0]==removed?right[1]:right[0];
            return std::array<I64,2>{l<0?0:pts[l].hi,r<0?den:pts[r].lo};
        };
        auto full=gap(-2);
        if(full[0]<full[1]){
            out<<x<<' '<<y<<" -1 "<<full[0]<<' '<<full[1]<<'\n';inserted++;
            continue;
        }
        for(int i=0;i<2;i++){
            int v=i?right[0]:left[0];
            if(v<0 || (i&&v==left[0]))continue;
            auto g=gap(v);
            if(g[0]<g[1]){
                out<<x<<' '<<y<<' '<<v<<' '<<g[0]<<' '<<g[1]<<'\n';swapped++;
            }
        }
    }
    std::cout<<p<<"*"<<q<<" scanned="<<1LL*n1*n2-n<<" insertions="<<inserted
             <<" single-deletion opportunities="<<swapped<<"\n";
}
