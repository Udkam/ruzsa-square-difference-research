# 锚点依赖的平方根选择需要多少信息

沿用[严格对数接触](strict-log-capacity-contacts-at-shrinking-widths.md)和[互素根去重矩](distinct-root-occupancy-at-log-contacts.md)的记号。在同一份真无平方差集 \(E\subset I_N\) 上，令 \(X\) 均匀取自 \(E\)，\(w_q(x)=|E\cap(x+q^2\mathbb Z)|/D(L)\in[0,K]\)，其中 \(K=16\)。固定一个满足去重矩定理的根族 \(\mathcal R\) 及阶数 \(k\)，记
\[
\tau=2^{6(\beta+\psi'(j))-\omega h^2(k-1)/8}.
\]
对每个互异的 \(k\) 元组，\(\mathbb E_X\prod_i w_{q_i}(X)\le\tau^k\)。

## 任意预定根分布

对 \(\mathcal R\) 上任意概率分布 \(\mu\)，写 \(\|\mu\|_\infty=\max_q\mu(q)\)。让 \(R\) 以 \(\mu\) 独立于 \(X\) 取样，则
\[
        \mathbb E_{X,R} w_R(X)
        \ \le\ \Lambda_\mu:=\tau+K(k-1)\|\mu\|_\infty.       \tag{1}
\]
给每根的权重换成 \(w'_q(x)=\mu(q)w_q(x)\)。有序去重乘积的平均总和至多
\[
\tau^k\sum_{q_1,\ldots,q_k\ \text{互异}}\prod_i\mu(q_i)\ \le\ \tau^k.
\]
每个单根权重至多 \(K\|\mu\|_\infty\)。用去重乘积的下界再取平均，得到式 (1)。这里无须 \(\mu\) 近似全带均匀，也允许它在看到整份 \(E\) 后再确定。该下界及加权 Jensen 步骤都有 [Lean 证明](../../MathlibResearch/DistinctRootMoments.lean)。

## 根可随实际锚点改变

令 \(P\) 为 \((X,R)\) 的任意联合分布，保持 \(X\) 均匀于 \(E\)，并令 \(P_0=P_X\otimes\mu\)。假定 \(\mu\) 在 \(P_R\) 的支撑上为正。对门槛 \(v>\Lambda_\mu\)，记 \(p=P\{w_R(X)\ge v\}\)。则以自然对数计，
\[
 I_P(X;R)+\mathrm{KL}(P_R\Vert\mu)
     \ \ge\ p\log(v/\Lambda_\mu)-H_2(p).                    \tag{2}
\]
这里 \(H_2(p)=-p\log p-(1-p)\log(1-p)\)。把联合概率的相对熵按事件及其补集分组，由对数和不等式得
\[
 \mathrm{KL}(P\Vert P_0)
 \ \ge\ p\log(p/a)+(1-p)\log((1-p)/(1-a)),
 \qquad a=P_0\{w_R(X)\ge v\}\le\Lambda_\mu/v .
\]
展开右边并舍掉 \((1-p)\log(1/(1-a))\ge0\)，即得式 (2)。左边的分解由将对数比拆成 \(P/(P_XP_R)\) 与 \(P_R/\mu\) 得到。若 \(a=0\)，绝对连续性给 \(p=0\)。此外，若每个概率比 \(P(x,q)/P_0(x,q)\) 都至多 \(e^A\)，直接对非负占位求和给 \(\mathbb E_P w_R(X)\le e^A\Lambda_\mu\)，这个版本可处理随尺度趋零的目标占位。

## 对短尺度比较的约束

取 \(\mu=P_R\)，则式 (2) 左边只剩 \(I_P(X;R)\)。对 \(d=1\)、\(h\asymp j^{1-\kappa}\)、\(k\asymp j^\kappa\) 和 \(\psi(x)=A x/(\log x)^\delta\)，有
\[
 \tau\le \exp[-c\,h/(\log j)^{1+\delta}].
\]
若 \(\|P_R\|_\infty\le Q^{-\epsilon}\)（固定 \(\epsilon>0\)），各根概率的最大值远小于这个曲率门槛。此时任何在固定正比例锚点上找到固定正占位的选择，都要求
\[
                       I_P(X;R)\gg h/(\log j)^{1+\delta}.
\]
因此，依赖锚点的选择若仍在多项式数量的根上分散，而且只从锚点读取 \(o(h/(\log j)^{1+\delta})\) 的信息，就无法保证固定正比例的高占位。固定有限根表不满足此处的最大原子假设。实际极值集是否存在可用于中点比较的例外单根，或存在需要较多信息的选择，仍需另外判定。

用 128 组人工权重表作独立有理数核算，检查式 (1) 的有限代数。[复算脚本](../../work/check_distinct_root_contact_occupancy.py)
