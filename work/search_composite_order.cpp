// Seek long orders in a modular product by replacing the smallest conflicting sublist.
#include <algorithm>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <random>
#include <sstream>
#include <vector>
using namespace std;
int main(int argc,char** argv) {
    if(argc<6) return 2;
    int p=atoi(argv[1]),q=atoi(argv[2]),target=atoi(argv[3]),seconds=atoi(argv[4]);
    int n=p*q;
    mt19937 gen(atoi(argv[5]));
    vector<int> ps(p,0),qs(q,0);
    for(int i=0;i<p;i++)ps[i*i%p]=1;
    for(int i=0;i<q;i++)qs[i*i%q]=1;
    vector<int> labels(q);for(int i=0;i<q;i++)labels[i]=i;
    if(argc>7){labels.clear();istringstream opts(argv[7]);int a;while(opts>>a)labels.push_back(a);n=p*labels.size();}
    vector<vector<unsigned char>> forbidden(n,vector<unsigned char>(n));
    for(int i=0;i<n;i++) for(int j=0;j<n;j++)
        forbidden[i][j]=ps[(j%p+p-i%p)%p] && qs[(labels[j/p]+q-labels[i/p])%q];
    vector<int> S,best,verts(n),marginal(n),split(n),last(n,-1000000);
    for(int i=0;i<n;i++)verts[i]=i;
    if(argc>6){istringstream f(argv[6]);int x;while(f>>x)S.push_back(x);}
    auto start=chrono::steady_clock::now();
    for(int it=0;chrono::duration<double>(chrono::steady_clock::now()-start).count()<seconds;it++){
        if(S.size()>best.size()){
            best=S;
            cout<<it<<" "<<best.size()<<":";
            for(int x:best)cout<<" "<<x;
            cout<<endl;
            if((int)best.size()>=target)return 0;
        }
        if(it%1200==1199) {
            if(it%4800==4799) S.clear();
            else S=best;
            shuffle(verts.begin(),verts.end(),gen);
            int drops=min<int>(S.size(),2+gen()%max(2,int(S.size()/3)));
            while(drops--)S.erase(S.begin()+gen()%S.size());
        }
        vector<char> inside(n,0);
        for(int v:S)inside[v]=1;
        shuffle(verts.begin(),verts.end(),gen);
        int score=1000000,choice=-1,position=-1,seen=0;
        for(int v:verts){
            if(inside[v])continue;
            int cost=0;for(int w:S)cost+=forbidden[v][w];
            int at=0,mi=cost,ties=1;
            for(int i=0;i<(int)S.size();i++) {
                int w=S[i];
                cost+=int(forbidden[w][v])-int(forbidden[v][w]);
                if(cost<mi){mi=cost;at=i+1;ties=1;}
                else if(cost==mi && gen()%++ties==0)at=i+1;
            }
            if(last[v]+int(2+gen()%8)>it && mi)continue;
            int priority=mi;
            if(priority<score){score=priority;choice=v;position=at;seen=1;}
            else if(priority==score && gen()%++seen==0){choice=v;position=at;}
            if(score==0 && seen>=3)break;
        }
        if(choice<0){S=best;continue;}
        vector<int> next;
        for(int i=0;i<=(int)S.size();i++) {
            if(i==position)next.push_back(choice);
            if(i==(int)S.size())break;
            int w=S[i];
            if(i<position ? forbidden[w][choice] : forbidden[choice][w])last[w]=it;
            else next.push_back(w);
        }
        S.swap(next);
        // Random linear extension by adjacent incomparable swaps.
        if(S.size()>1) for(int i=0;i<(int)S.size();i++){
            int j=gen()%(S.size()-1);
            if(!forbidden[S[j+1]][S[j]])swap(S[j],S[j+1]);
        }
    }
}
