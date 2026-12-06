#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <fstream>
#include <map>
#include <string>
#include <vector>
using std::array;
using std::vector;
using EdgeRows=vector<vector<int>>;
using Wide=__int128_t;
using UWide=unsigned __int128;
using U32=uint32_t;
using U64=uint64_t;
using std::max;
static inline Wide mul_div_rate(Wide x, Wide r, Wide unit) {
    UWide ux = UWide(x), ur = UWide(r), uu = UWide(unit);
    return Wide((ux / uu) * ur + ((ux % uu) * ur) / uu);
}
static FILE *source;
template<class T> T read_one(){
    T r{};
    if(std::fread(&r,sizeof(T),1,source)!=1)std::abort();
    return r;
}
EdgeRows rows(int n){
    EdgeRows ans(n);
    for(auto &r:ans){
        const int k=read_one<U32>();
        r.reserve(k);
        for(int i=0;i<k;i++)r.push_back(read_one<U32>());
    }
    return ans;
}
EdgeRows invert(const EdgeRows& e){
    EdgeRows a(e.size());
    for(int j=0;j<int(e.size());j++)for(int i:e[j])a[i].push_back(j);
    return a;
}
std::string fmt(Wide a){
    if(a<0)return "-"+fmt(-a);
    if(a<10)return std::to_string(int(a));
    return fmt(a/10)+std::to_string(int(a%10));
}
void write_chord_bins(const char* path, Wide span, const vector<Wide>& widths, int shift_bits = 10) {
    // Group integer widths into power-of-two relative bins. For each bin,
    // sum the exact coefficients in the concavity chord at both endpoints.
    struct Bin { U64 count = 0; Wide high_weight = 0; };
    std::map<std::pair<Wide,Wide>,Bin> bins;
    for(Wide w : widths){
        assert(0 < w && w <= span);
        U64 top = U64(UWide(w) >> 64);
        int exponent = top ? 127 - __builtin_clzll(top) : 63 - __builtin_clzll(U64(w));
        Wide step = Wide(1) << std::max(0, exponent - shift_bits);
        Wide lo = (w / step) * step;
        Wide hi = std::min(span, lo + step);
        auto& bin = bins[{lo,hi}];
        ++bin.count;
        bin.high_weight += w - lo;
    }
    std::ofstream out(path);
    out << fmt(span) << '\n';
    for(const auto& [limits,bin] : bins){
        const auto [lo,hi] = limits;
        assert(0 <= bin.high_weight && bin.high_weight <= Wide(bin.count) * (hi - lo));
        out << fmt(lo) << ' ' << fmt(hi) << ' ' << bin.count << ' ' << fmt(bin.high_weight) << '\n';
    }
    out.close();
    assert(out);
}
struct Graph {
    int n, count[2];
    vector<U64> weights;
    array<vector<int>,2> ids;
    array<EdgeRows,2> axes;
    EdgeRows covers,all;
    explicit Graph(const char* path) {
        source=std::fopen(path,"rb");
        if(!source)std::abort();
        n=read_one<U32>();
        for(int k=0;k<2;k++)count[k]=read_one<U32>();
        for(int i=0;i<n;i++)weights.push_back(read_one<U64>());
        for(int k=0;k<2;k++)
            for(int i=0;i<n;i++)ids[k].push_back(read_one<U32>());
        for(int k=0;k<2;k++)axes[k]=rows(count[k]);
        covers=rows(n);all=rows(n);
        assert(std::fgetc(source)==EOF);
        std::fclose(source);
    }
};
struct Direction {
    const Graph& graph;
    const bool reversed;
    const EdgeRows outer,inner;
    const array<EdgeRows,2> axes;
    array<vector<char>,2> need_summary;
    Direction(const Graph& g,bool r):graph(g),reversed(r),
        outer(r?invert(g.all):g.all),inner(r?invert(g.covers):g.covers),
        axes{r?invert(g.axes[0]):g.axes[0],r?invert(g.axes[1]):g.axes[1]} {
        for(int k=0;k<2;k++)need_summary[k].assign(g.n,0);
        for(int a=0;a<g.n;a++)for(int b:outer[a]){
            const int k=g.ids[0][a]==g.ids[0][b]?0:g.ids[1][a]==g.ids[1][b]?1:2;
            if(k<2)need_summary[k][b]=1;
        }
    }

    // In path mode these are longest distances before the vertex in this direction.
    // In fixed mode each entry is an assigned distance from that side before its vertex.
    // We return the largest such distance *after* an adjacent predecessor.
    Wide sweep(vector<Wide>& output,const vector<Wide>& widths,
               const vector<Wide>* fixed=nullptr) const {
        const int n=graph.n;
        Wide global=0;
        array<vector<Wide>,2> summaries,raw,ext;
        for(int k=0;k<2;k++){
            summaries[k].resize(size_t(n)*graph.count[k]);
            ext[k].resize(graph.count[k]);raw[k].resize(graph.count[k]);
        }
        vector<Wide> full(n),local(n);
        for(int step=0;step<n;step++) {
            const int a=reversed?n-1-step:step;
            Wide external=0;
            for(int k=0;k<2;k++)std::fill(ext[k].begin(),ext[k].end(),0);
            for(int b:outer[a]){
                const int k=graph.ids[0][a]==graph.ids[0][b]?0:
                            graph.ids[1][a]==graph.ids[1][b]?1:2;
                if(k==2){external=max(external,full[b]);continue;}
                const int cnt=graph.count[k];
                const Wide *previous=summaries[k].data()+size_t(b)*cnt;
                for(int j=0;j<cnt;j++)ext[k][j]=max(ext[k][j],previous[j]);
            }
            for(int k=0;k<2;k++)std::fill(raw[k].begin(),raw[k].end(),0);
            for(int ss=0;ss<n;ss++){
                const int t=reversed?n-1-ss:ss;
                const size_t pos=size_t(a)*n+t;
                Wide before=max(external,max(ext[0][graph.ids[0][t]],ext[1][graph.ids[1][t]]));
                for(int u:inner[t])before=max(before,local[u]);
                output[pos]=before;
                local[t]=fixed?(*fixed)[pos]:(before+widths[pos]);
                full[a]=max(full[a],local[t]);
                for(int k=0;k<2;k++){
                    auto& x=raw[k][graph.ids[k][t]]; x=max(x,local[t]);
                }
            }
            for(int k=0;k<2;k++){
               if(!need_summary[k][a])continue;
               for(int target=0;target<graph.count[k];target++){
                   Wide m=0;
                   for(int t:axes[k][target])m=max(m,raw[k][t]);
                   summaries[k][size_t(a)*graph.count[k]+target]=m;
               }
            }
            global=max(global,full[a]);
        }
        return global;
    }
};

// Suggest a piecewise linear, increasing integer clock from the derivatives
// of the moment. Only the rounded clock and recomputed path span are credited.
Wide retime(vector<Wide>& starts, vector<Wide>& widths, Wide span, double power, int max_cells = 65536, Wide rate_unit = Wide(1) << 32) {
    const int cells = span<max_cells?int(span):max_cells;
    vector<Wide> breaks(cells+1), revised(cells+1), rates(cells);
    vector<double> boundary(cells), coverage(cells+1);
    for (int k=0;k<=cells;k++) breaks[k]=Wide((UWide(span)*UWide(k)+UWide(cells-1))/UWide(cells));
    auto cell = [&](Wide time) {
        UWide idx=(UWide(time)*UWide(cells))/UWide(span);
        return idx>=UWide(cells)?(cells-1):int(idx);
    };

    double objective=0;
    for (size_t i=0;i<widths.size();i++) {
        const Wide a=starts[i], b=a+widths[i];
        const int first=cell(a), last=cell(b);
        const double width=double(widths[i])/double(span);
        const double moment=std::pow(width,power);
        const double derivative=moment/width;
        objective+=moment;
        if (first==last) {
            boundary[first]+=derivative*double(widths[i]);
        } else {
            boundary[first]+=derivative*double(breaks[first+1]-a);
            boundary[last]+=derivative*double(b-breaks[last]);
            coverage[first+1]+=derivative;
            coverage[last]-=derivative;
        }
    }
    double running=0;
    for (int k=0;k<cells;k++) {
        running+=coverage[k];
        const Wide length=breaks[k+1]-breaks[k];
        const double factor=(running+boundary[k]/double(length))/objective;
        rates[k]=std::max(Wide(1),Wide(std::clamp(factor,0.,16.)*double(rate_unit)));
        revised[k+1]=revised[k]+mul_div_rate(length,rates[k],rate_unit);
    }
    auto clock = [&](Wide time) {
        const int k=cell(time);
        return revised[k]+mul_div_rate(time-breaks[k],rates[k],rate_unit);
    };
    // Each piece loses less than one integer unit to rounding. For a narrow
    // input interval check directly before committing a new clock.
    if (*std::min_element(widths.begin(),widths.end())<rate_unit*(cells+1)) {
        for (size_t i=0;i<widths.size();i++)
            if(clock(starts[i]+widths[i])==clock(starts[i]))return span;
    }
    for (size_t i=0;i<widths.size();i++) {
        const Wide new_start=clock(starts[i]);
        widths[i]=clock(starts[i]+widths[i])-new_start;
        starts[i]=new_start;
        assert(widths[i]>0);
    }
    return revised.back();
}

int main(int argc,char** argv){
    if(argc<2)return 1;
    Graph g(argv[1]);
    const int n=g.n;
    const int rounds=argc>=3?std::atoi(argv[2]):1;
    const size_t n2=size_t(n)*n;
    vector<Wide> widths(n2),left(n2),right(n2);
    for(int a=0;a<n;a++)
        for(int t=0;t<n;t++)widths[size_t(a)*n+t]=Wide(g.weights[a])*g.weights[t];
    const long double f=0.06811505925836L;
    const Wide initBase=Wide(9999999218567850ULL)*9999999218567850ULL;
    long double oldZ=0;
    for(auto w:g.weights)oldZ+=std::pow((long double)w/9999999218567850.0L,f);
    oldZ*=oldZ;
    Direction forward(g,false),backward(g,true);
    for(int round=0;round<rounds;round++){
        Wide L=forward.sweep(left,widths);
        Wide H=backward.sweep(right,widths);
        assert(H==L && L<=initBase);
        std::cout<<"round "<<round<<" span "<<fmt(L)<<" savings "<<fmt(initBase-L)<<std::endl;
        for(size_t i=0;i<n2;i++){
            // Store new left endpoint as a distance from the right boundary.
            right[i]=L-(left[i]+L-right[i]-widths[i])/2;
        }
        backward.sweep(left,widths,&right);
        int changed=0;
        long double z=0;
        for(size_t i=0;i<n2;i++){
            Wide nw=right[i]-left[i];
            if(nw<widths[i])std::abort();
            changed+=nw>widths[i];
            widths[i]=nw;
            z+=std::pow((long double)nw/(long double)L,f);
        }
        std::cout.precision(19);
        std::cout<<"expanded "<<changed<<" moment "<<z<<" ratio gain "<<(z/oldZ-1)<<std::endl;
        if(argc<4 || round!=rounds-1)continue;
        const std::string mode=argc>=5?argv[4]:"widths";
        Wide span=forward.sweep(left,widths);
        assert(span==L);
        if(mode=="retimed-chords" || mode=="retimed-widths" || mode=="interleaved-chords"){
            const int repeats=argc>=6?std::atoi(argv[5]):10;
            const bool interleave=(mode=="interleaved-chords");
            const int max_cells=interleave?(argc>=7?std::atoi(argv[6]):1048576):65536;
            const Wide r_unit=interleave?(Wide(1)<<30):(Wide(1)<<32);
            const double pow_f=interleave?0.06813342:double(f);
            for(int t=0;t<repeats;t++){
                span=forward.sweep(left,widths);
                const Wide mapped_span=retime(left,widths,span,pow_f,max_cells,r_unit);
                span=forward.sweep(left,widths);
                assert(span<=mapped_span);
                if(interleave){
                    Wide H2=backward.sweep(right,widths);
                    assert(H2==span);
                    for(size_t i=0;i<n2;i++)right[i]=span-(left[i]+span-right[i]-widths[i])/2;
                    backward.sweep(left,widths,&right);
                    for(size_t i=0;i<n2;i++){
                        Wide nw=right[i]-left[i];
                        if(nw<widths[i])std::abort();
                        widths[i]=nw;
                    }
                    span=forward.sweep(left,widths);
                }
                double moment=0;
                for(Wide w:widths)moment+=std::pow(double(w)/double(span),pow_f);
                std::cout<<"retime "<<t+1<<" span "<<fmt(span)<<" moment "<<moment<<std::endl;
            }
        }
        if(mode=="chords" || mode=="retimed-chords"){
            write_chord_bins(argv[3],span,widths,10);
        } else if(mode=="interleaved-chords"){
            const int sbits=argc>=8?std::atoi(argv[7]):11;
            write_chord_bins(argv[3],span,widths,sbits);
        } else {
            FILE* out=std::fopen(argv[3],"wb");
            assert(out && std::fwrite(widths.data(),sizeof(Wide),n2,out)==n2);
            std::fclose(out);
        }
    }
}
