// A directed triangle above three copies of a Paley tournament.
// Usage: check_paley_triangle <prime = 3 mod 4> <proved prime capacity> <target>.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using Mask = __uint128_t;

int lowest_element(Mask mask) {
    auto low = static_cast<std::uint64_t>(mask);
    if (low != 0) return __builtin_ctzll(low);
    return 64 + __builtin_ctzll(static_cast<std::uint64_t>(mask >> 64));
}

int cardinality(Mask mask) {
    return __builtin_popcountll(static_cast<std::uint64_t>(mask))
         + __builtin_popcountll(static_cast<std::uint64_t>(mask >> 64));
}

class TriangleSearch {
    int prime_, capacity_, target_;
    int first_size_, second_size_, third_size_;
    Mask universe_;
    std::vector<Mask> successors_, successors_with_self_, predecessors_with_self_;
    std::vector<Mask> reaches_first_prefix_;
    std::vector<int> last_predecessor_, reachable_prefix_, first_, second_, third_;
    std::uint64_t anchors_ = 0, nodes_ = 0, leaves_ = 0;

    // An inexpensive necessary condition using only the prime tournament.
    bool contains_chain(Mask available, int needed) const {
        if (needed == 0) return true;
        if (cardinality(available) < needed) return false;
        for (Mask rest = available; rest; rest &= rest - 1) {
            int x = lowest_element(rest);
            if (contains_chain(available & successors_[x], needed - 1)) return true;
        }
        return false;
    }

    bool complete_third(Mask available, int needed) {
        if (needed == 0) return true;
        if (cardinality(available) < needed) return false;
        for (Mask rest = available; rest; rest &= rest - 1) {
            int x = lowest_element(rest);
            Mask next = available & successors_[x];
            for (std::size_t j = 0; j < second_.size(); ++j) {
                // A later point of the third fibre cannot reach x through the first two.
                if ((successors_with_self_[second_[j]] >> x) & 1)
                    next &= ~reaches_first_prefix_[reachable_prefix_[j] + 1];
            }
            third_.push_back(x);
            if (complete_third(next, needed - 1)) return true;
            third_.pop_back();
        }
        return false;
    }

    bool enumerate_second(Mask available, int last_reachable_index, Mask third_pool) {
        ++nodes_;
        int missing = second_size_ - static_cast<int>(second_.size());
        if (cardinality(third_pool) < third_size_ || cardinality(available) < missing)
            return false;
        if (missing == 0) {
            ++leaves_;
            return complete_third(third_pool, third_size_);
        }
        if (missing <= 2 && cardinality(third_pool) < third_size_ + 9
                         && !contains_chain(third_pool, third_size_))
            return false;
        for (Mask rest = available; rest; rest &= rest - 1) {
            int y = lowest_element(rest);
            int index = std::max(last_reachable_index, last_predecessor_[y]);
            Mask self_return = reaches_first_prefix_[index + 1] & successors_with_self_[y];
            second_.push_back(y);
            reachable_prefix_.push_back(index);
            if (enumerate_second(available & successors_[y], index, third_pool & ~self_return))
                return true;
            second_.pop_back();
            reachable_prefix_.pop_back();
        }
        return false;
    }

    bool enumerate_first(Mask available) {
        int missing = first_size_ - static_cast<int>(first_.size());
        if (cardinality(available) < missing) return false;
        if (missing == 0) {
            ++anchors_;
            reaches_first_prefix_.assign(first_size_ + 1, 0);
            last_predecessor_.assign(prime_, -1);
            for (int i = 0; i < first_size_; ++i) {
                reaches_first_prefix_[i + 1] = reaches_first_prefix_[i]
                                               | predecessors_with_self_[first_[i]];
                for (Mask rest = successors_with_self_[first_[i]]; rest; rest &= rest - 1)
                    last_predecessor_[lowest_element(rest)] = i;
            }
            return enumerate_second(universe_, -1, universe_);
        }
        for (Mask rest = available; rest; rest &= rest - 1) {
            int x = lowest_element(rest);
            first_.push_back(x);
            if (enumerate_first(available & successors_[x])) return true;
            first_.pop_back();
        }
        return false;
    }

public:
    TriangleSearch(int prime, int capacity, int target)
        : prime_(prime), capacity_(capacity), target_(target), universe_((Mask(1) << prime) - 1),
          successors_(prime), successors_with_self_(prime), predecessors_with_self_(prime) {
        for (int base = 0; base < prime_; ++base) {
            for (int unit = 1; unit < prime_; ++unit)
                successors_[base] |= Mask(1) << ((base + unit * unit) % prime_);
            successors_with_self_[base] = successors_[base] | (Mask(1) << base);
            predecessors_with_self_[base] = universe_ ^ successors_[base];
        }
    }

    void run() {
        for (first_size_ = capacity_; 3 * first_size_ >= target_; --first_size_) {
            for (second_size_ = first_size_; 2 * second_size_ >= target_ - first_size_;
                 --second_size_) {
                third_size_ = target_ - first_size_ - second_size_;
                if (third_size_ < 0) continue;
                first_ = {0, 1};
                second_.clear();
                third_.clear();
                reachable_prefix_.clear();
                anchors_ = nodes_ = leaves_ = 0;
                bool found = enumerate_first(successors_[0] & successors_[1]);
                std::cout << prime_ << " sizes " << first_size_ << ' ' << second_size_ << ' '
                          << third_size_ << " anchors " << anchors_ << " nodes " << nodes_
                          << " terminals " << leaves_ << " found " << found << '\n';
                if (found) {
                    for (const auto& group : {first_, second_, third_}) {
                        for (int x : group) std::cout << ' ' << x;
                        std::cout << '\n';
                    }
                    return;
                }
            }
        }
    }
};

int main(int argc, char** argv) {
    if (argc != 4) return 2;
    int prime = std::atoi(argv[1]), capacity = std::atoi(argv[2]), target = std::atoi(argv[3]);
    if (prime < 3 || prime >= 128 || prime % 4 != 3 || capacity < 2
        || capacity > prime || target < 4 || target > 3 * capacity)
        return 2;
    for (int i = 2; i * i <= prime; ++i)
        if (prime % i == 0) return 2;
    TriangleSearch(prime, capacity, target).run();
}
