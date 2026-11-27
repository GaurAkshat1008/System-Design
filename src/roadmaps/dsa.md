# DSA Roadmap: Basic to Expert

Nov 27, 2026 · @Akshat Gaur

## How to use this roadmap

You are done when you can take an unseen LeetCode medium, name its pattern within 5 minutes, and code a clean, tested solution in under 25 minutes while talking. This doc gets you there in 6 weeks: 10 phases, about 175 linked problems, and three gates. It pairs with the LLD roadmap and the system design course; run them in parallel (about 2 hours of DSA a day, 1 hour of LLD or system design).

**How each phase works**

1. Tick the topic checklist as you learn each idea. Read the linked explainer if a topic is new.
2. Do the problems in order. Set each row's Status as you go: Solved (unaided), Needed hint, Revisit, Mastered (solved again cold after 7+ days).
3. Anything marked Needed hint or Revisit goes into your spaced-repetition queue (see the 6-week plan at the end).
4. Time-box: 25 minutes on a medium, 40 on a hard. Stuck past that → read the approach only, close it, code it yourself, mark Needed hint.

**What SDE-2 DSA rounds look like (approximate, from widely shared 2025–26 interview reports)**

| Stage | Typical format | What passes |
| --- | --- | --- |
| Online assessment | 2–3 problems in 60–90 min (HackerRank / CodeSignal / HackerEarth) | All tests on 2 problems; mediums, sometimes one hard |
| Coding round 1 | 1–2 mediums in 45–60 min | Optimal approach + clean code + complexity stated |
| Coding round 2 | 1 medium-hard, or a medium with follow-ups | Handles follow-ups (streams, scale, memory limits) |
| Bar raiser / hiring manager | Sometimes a light DSA problem plus projects | Clear communication, testing your own code |

**Language.** Use the language you are fastest in. Python is the usual pick for speed (heapq, collections, bisect); TypeScript is fine if you are faster there, but know how to write a heap by hand since JS has none built in. Interviewers at Amazon, Microsoft and most Indian startups accept either.

**The answer framework (say it out loud every time)**

1. **Clarify** (2 min): input size, ranges, duplicates, negatives, empty input, sorted or not.
2. **Examples** (2 min): one normal case, one edge case, worked by hand.
3. **Brute force** (1 min): state it and its complexity. Never code it unless asked.
4. **Optimise** (5 min): name the pattern ("sliding window because the answer is a contiguous range"), state target time and space.
5. **Code** (15 min): small helper functions, meaningful names, no premature micro-optimisation.
6. **Test** (5 min): dry-run your edge case line by line, then fix bugs before the interviewer finds them.
7. **Complexity + follow-ups**: final time and space, then what changes if data is streamed or does not fit in memory.

**Resources**

| Resource | Use it for |
| --- | --- |
| [NeetCode practice (NeetCode 150)](https://neetcode.io/practice) | Video explanations of most problems below |
| [Striver's A2Z DSA sheet](https://takeuforward.org/strivers-a2z-dsa-course/strivers-a2z-dsa-course-sheet-2) | Deeper theory and extra practice per topic |
| [Grind 75 (Tech Interview Handbook)](https://www.techinterviewhandbook.org/grind75) | A time-boxed core list if you fall behind |
| [Tech Interview Handbook: algorithms cheat sheets](https://www.techinterviewhandbook.org/algorithms/study-cheatsheet/) | One-page recap per topic before interviews |
| [CP-Algorithms](https://cp-algorithms.com/) | Expert topics: segment trees, KMP, Z-function, DSU |
| [VisuAlgo](https://visualgo.net/en) | Animations of sorting, trees, graphs, heaps |
| [Big-O cheat sheet](https://www.bigocheatsheet.com/) | Complexity of common operations |
| [LeetCode explore: study plans](https://leetcode.com/studyplan/) | LeetCode 75 and Top Interview 150 as extra drills |

## Phase 1 — Foundations: complexity, arrays, strings, hashing (Basic, \~4 days)

Goal: state the time and space of any loop you write without thinking, and reach for a hash map or prefix sum the moment a problem asks "have I seen this before?" or "sum of a range".

**Topics**

- [ ] Big-O for time and space; amortised cost (dynamic array append); reading constraints (n ≤ 10^5 means O(n log n) or better)
- [ ] Arrays and dynamic arrays; in-place updates; two-index swaps
- [ ] Strings: immutability, building with a list/array then join, character counts with a 26-slot array
- [ ] Hash map and hash set: O(1) average lookups, counting, grouping by a key
- [ ] Prefix sums and difference arrays; prefix sum + hash map for "subarray with sum K"
- [ ] Kadane's algorithm (best subarray ending here)
- [ ] Matrix traversal: row/column order, spiral, in-place rotation
- [ ] Sorting: merge sort and quicksort by hand, counting sort, when a built-in sort is fine; custom comparators
- [ ] Index tricks: cyclic sort, marking visited by sign, Boyer–Moore majority vote

Explainers: [Tech Interview Handbook: arrays](https://www.techinterviewhandbook.org/algorithms/array/) · [hash tables](https://www.techinterviewhandbook.org/algorithms/hash-table/) · [strings](https://www.techinterviewhandbook.org/algorithms/string/)

**Problems**

| # | Problem | Level | Pattern | Status |
| --- | --- | --- | --- | --- |
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Hash map of complements |  |
| 2 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Hash set |  |
| 3 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Character counts |  |
| 4 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Running minimum |  |
| 5 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Boyer–Moore vote |  |
| 6 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Group by key |  |
| 7 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | Count + bucket sort |  |
| 8 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | Prefix and suffix products |  |
| 9 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Hash set, start-of-run check |  |
| 10 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | Kadane |  |
| 11 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | Prefix sum + hash map |  |
| 12 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | Hash sets per row/col/box |  |
| 13 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium | Boundary traversal |  |
| 14 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | Transpose + reverse |  |
| 15 | [Next Permutation](https://leetcode.com/problems/next-permutation/) | Medium | Scan from the right |  |
| 16 | [First Missing Positive](https://leetcode.com/problems/first-missing-positive/) | Hard | Cyclic sort in place |  |

## Phase 2 — Two pointers and sliding window (Basic → Intermediate, \~4 days)

Goal: recognise "contiguous range" and "pair in a sorted array" instantly, and write the variable-size window template from memory, including the "at most K minus at most K−1" trick for exact counts.

**Topics**

- [ ] Opposite-end pointers on a sorted array (pair sums, palindromes)
- [ ] Read/write pointers for in-place filtering and dedup
- [ ] Dutch national flag (three-way partition)
- [ ] Fixed-size window: add the new element, drop the old one
- [ ] Variable-size window: expand right, shrink left while invalid; track counts in a map
- [ ] Exactly K = atMost(K) − atMost(K−1)
- [ ] When a window fails: negative numbers break "shrink while sum > target" (use prefix sums instead)

Explainers: [Tech Interview Handbook: two pointers and sliding window](https://www.techinterviewhandbook.org/algorithms/array/#techniques) · [NeetCode roadmap](https://neetcode.io/roadmap)

**Problems**

| # | Problem | Level | Pattern | Status |
| --- | --- | --- | --- | --- |
| 1 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Opposite ends |  |
| 2 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | Read/write pointers |  |
| 3 | [Two Sum II – Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | Opposite ends |  |
| 4 | [3Sum](https://leetcode.com/problems/3sum/) | Medium | Sort + two pointers, skip duplicates |  |
| 5 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | Move the shorter side |  |
| 6 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium | Dutch national flag |  |
| 7 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | Variable window + last-seen map |  |
| 8 | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Medium | Window with max-frequency |  |
| 9 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Medium | Fixed window of counts |  |
| 10 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | Shrinking window |  |
| 11 | [Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/) | Medium | At most K distinct |  |
| 12 | [Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Medium | Window with K flips |  |
| 13 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard | Two pointers with running maxima |  |
| 14 | [Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers/) | Hard | atMost(K) − atMost(K−1) |  |
| 15 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | Window with a "needed" counter |  |

## Phase 3 — Binary search (Intermediate, \~3 days)

Goal: write one bug-free template (lo, hi, loop condition, which half to keep) and apply it both to sorted arrays and to "search on the answer", where you binary search the smallest value that makes a yes/no check pass.

**Topics**

- [ ] One template: `lo, hi = 0, n` with `while lo < hi`, mid = lo + (hi − lo) // 2; know why it never loops forever
- [ ] Lower bound and upper bound (first index ≥ x, first index > x); `bisect` in Python
- [ ] Rotated arrays: decide which half is sorted, then which half holds the target
- [ ] 2D matrix as a flattened 1D array
- [ ] Search on the answer: monotonic check function + binary search over the value range
- [ ] Binary search on real numbers (fixed iteration count)
- [ ] Partition-based search (median of two sorted arrays)

Explainers: [Tech Interview Handbook: binary search](https://www.techinterviewhandbook.org/algorithms/binary-search/) · [CP-Algorithms: binary search](https://cp-algorithms.com/num_methods/binary_search.html)

**Problems**

| # | Problem | Level | Pattern | Status |
| --- | --- | --- | --- | --- |
| 1 | [Binary Search](https://leetcode.com/problems/binary-search/) | Easy | Template |  |
| 2 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy | Lower bound |  |
| 3 | [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium | Lower + upper bound |  |
| 4 | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium | Flattened index |  |
| 5 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Medium | Compare mid with hi |  |
| 6 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | Find the sorted half |  |
| 7 | [Find Peak Element](https://leetcode.com/problems/find-peak-element/) | Medium | Follow the rising slope |  |
| 8 | [Single Element in a Sorted Array](https://leetcode.com/problems/single-element-in-a-sorted-array/) | Medium | Parity of index |  |
| 9 | [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | Medium | Upper bound on timestamps |  |
| 10 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Medium | Search on the answer |  |
| 11 | [Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Medium | Search on the answer |  |
| 12 | [Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/) | Medium | Search on the answer |  |
| 13 | [Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | Hard | Search on the answer + greedy check |  |
| 14 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Hard | Partition search |  |

## Phase 4 — Linked lists, stacks, queues, monotonic stack (Intermediate, \~4 days)

Goal: manipulate pointers without losing nodes (dummy head, fast/slow), and spot "next greater / previous smaller" problems as a monotonic stack in O(n).

**Topics**

- [ ] Singly and doubly linked lists; dummy head node; draw the pointers before coding
- [ ] Reversal: iterative (prev, curr, next) and in groups of k
- [ ] Fast and slow pointers: middle node, cycle detection, cycle start (Floyd)
- [ ] Merging and splitting lists; the "nth from end" gap trick
- [ ] Stack: matching brackets, expression evaluation, undo history
- [ ] Min stack (store the running minimum with each value)
- [ ] Monotonic stack: next greater element, previous smaller, histogram areas
- [ ] Queue, deque and circular buffer; queue with two stacks
- [ ] Monotonic deque for sliding-window maximum

Explainers: [Tech Interview Handbook: linked lists](https://www.techinterviewhandbook.org/algorithms/linked-list/) · [stacks](https://www.techinterviewhandbook.org/algorithms/stack/) · [queues](https://www.techinterviewhandbook.org/algorithms/queue/)

**Problems**

| # | Problem | Level | Pattern | Status |
| --- | --- | --- | --- | --- |
| 1 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | Iterative reversal |  |
| 2 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | Dummy head |  |
| 3 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy | Fast/slow |  |
| 4 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | Stack |  |
| 5 | [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy | Two stacks, amortised O(1) |  |
| 6 | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Medium | Floyd cycle start |  |
| 7 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | Two pointers with a gap |  |
| 8 | [Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | Middle + reverse + merge |  |
| 9 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | Carry through lists |  |
| 10 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | Hash map or interleaving |  |
| 11 | [Min Stack](https://leetcode.com/problems/min-stack/) | Medium | Stack of (value, min) |  |
| 12 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | Operand stack |  |
| 13 | [Decode String](https://leetcode.com/problems/decode-string/) | Medium | Stack of (count, partial string) |  |
| 14 | [Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | Medium | Stack simulation |  |
| 15 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Medium | Monotonic stack |  |
| 16 | [Online Stock Span](https://leetcode.com/problems/online-stock-span/) | Medium | Monotonic stack, streaming |  |
| 17 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | Previous/next smaller |  |
| 18 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | Monotonic deque |  |

Stretch: [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) (Hard) and [Basic Calculator](https://leetcode.com/problems/basic-calculator/) (Hard) both come up in Amazon and Microsoft reports.

## Phase 5 — Recursion and backtracking (Intermediate, \~3 days)

Goal: write the choose → explore → un-choose template without thinking, prune early, and state the exponential complexity honestly (2^n subsets, n! permutations).

**Topics**

- [ ] Recursion basics: base case, call stack depth, recursion limit in Python
- [ ] Recursion tree and how to count its nodes for complexity
- [ ] Backtracking template: path, choices, undo after the recursive call
- [ ] Subsets vs combinations vs permutations (start index vs used\[\] array)
- [ ] Skipping duplicates: sort first, skip `nums[i] == nums[i-1]` at the same depth
- [ ] Pruning: stop when the partial sum exceeds the target or the board is invalid
- [ ] Grid backtracking: mark visited, restore on return
- [ ] Divide and conquer: fast power, merge sort as recursion

Explainers: [Tech Interview Handbook: recursion](https://www.techinterviewhandbook.org/algorithms/recursion/) · [LeetCode explore: recursion I](https://leetcode.com/explore/learn/card/recursion-i/)

**Problems**

| # | Problem | Level | Pattern | Status |
| --- | --- | --- | --- | --- |
| 1 | [Pow(x, n)](https://leetcode.com/problems/powx-n/) | Medium | Divide and conquer |  |
| 2 | [Subsets](https://leetcode.com/problems/subsets/) | Medium | Include / exclude |  |
| 3 | [Subsets II](https://leetcode.com/problems/subsets-ii/) | Medium | Sort + skip duplicates |  |
| 4 | [Permutations](https://leetcode.com/problems/permutations/) | Medium | used\[\] array |  |
| 5 | [Permutations II](https://leetcode.com/problems/permutations-ii/) | Medium | used\[\] + skip duplicates |  |
| 6 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium | Reuse allowed, start index |  |
| 7 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | Medium | No reuse, skip duplicates |  |
| 8 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium | Product of choices |  |
| 9 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | Open/close counters |  |
| 10 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Medium | Cut points + palindrome check |  |
| 11 | [Word Search](https://leetcode.com/problems/word-search/) | Medium | Grid DFS with restore |  |
| 12 | [N-Queens](https://leetcode.com/problems/n-queens/) | Hard | Column and diagonal sets |  |
| 13 | [Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) | Hard | Constraint backtracking |  |

## Phase 6 — Trees and binary search trees (Intermediate, \~5 days)

Goal: for any tree problem, decide in one minute whether it is top-down (pass state to children), bottom-up (return a value to the parent) or level-by-level (BFS), and write it recursively and iteratively.

**Topics**

- [ ] Pre-, in-, post-order traversal: recursive and with an explicit stack
- [ ] Level-order BFS with a queue; processing one level at a time
- [ ] Top-down DFS (carry a running value) vs bottom-up DFS (return height, sums, flags)
- [ ] The "global answer + return a different value" trick (diameter, max path sum)
- [ ] BST property: in-order is sorted; valid ranges (low, high) for each node
- [ ] Lowest common ancestor in a BST and in a general tree
- [ ] Building trees from traversals; serialising with null markers
- [ ] Tree to graph: parent pointers for "distance K" style problems
- [ ] Self-balancing trees (AVL, red-black) at the concept level only: why lookups stay O(log n)

Explainers: [Tech Interview Handbook: trees](https://www.techinterviewhandbook.org/algorithms/tree/) · [VisuAlgo: BST](https://visualgo.net/en/bst)

**Problems**

| # | Problem | Level | Pattern | Status |
| --- | --- | --- | --- | --- |
| 1 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | Bottom-up DFS |  |
| 2 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy | Recursion |  |
| 3 | [Same Tree](https://leetcode.com/problems/same-tree/) | Easy | Paired DFS |  |
| 4 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy | Global answer + height |  |
| 5 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy | Height with early exit |  |
| 6 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | BFS by level |  |
| 7 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | BFS, last of each level |  |
| 8 | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | Medium | BFS + direction flag |  |
| 9 | [Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | Medium | Top-down running max |  |
| 10 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | Range bounds |  |
| 11 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | Iterative in-order |  |
| 12 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | BST split point |  |
| 13 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | Bottom-up found flags |  |
| 14 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | Index map + recursion |  |
| 15 | [Path Sum II](https://leetcode.com/problems/path-sum-ii/) | Medium | DFS + backtracking path |  |
| 16 | [All Nodes Distance K in Binary Tree](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/) | Medium | Parent map + BFS |  |
| 17 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | Global answer + best single branch |  |
| 18 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Hard | Pre-order with null markers |  |

## Phase 7 — Heaps, intervals and greedy (Intermediate → Advanced, \~4 days)

Goal: use a heap whenever a problem says "top K", "K-th", "merge K" or "next smallest so far"; sort intervals by start (or end) before anything else; and justify a greedy choice with an exchange argument rather than a hunch.

**Topics**

- [ ] Binary heap: push/pop O(log n), heapify O(n); min-heap vs max-heap (negate in Python)
- [ ] Top-K with a size-K heap: O(n log K)
- [ ] Two heaps for a running median
- [ ] K-way merge with a heap of (value, list index)
- [ ] Quickselect for K-th element in average O(n)
- [ ] Intervals: sort by start to merge, sort by end to keep the most non-overlapping
- [ ] Sweep line: +1 at start, −1 at end (meeting rooms, car pooling)
- [ ] Greedy: when local best is globally best; exchange argument; counter-examples that break greedy (coin change)
- [ ] Scheduling with a heap of free times (task scheduler)

Explainers: [Tech Interview Handbook: heaps](https://www.techinterviewhandbook.org/algorithms/heap/) · [intervals](https://www.techinterviewhandbook.org/algorithms/interval/)

**Problems**

| # | Problem | Level | Pattern | Status |
| --- | --- | --- | --- | --- |
| 1 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy | Size-K min-heap |  |
| 2 | [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Easy | Max-heap simulation |  |
| 3 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium | Heap or quickselect |  |
| 4 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium | Size-K max-heap |  |
| 5 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium | Heap + cooldown queue |  |
| 6 | [Reorganize String](https://leetcode.com/problems/reorganize-string/) | Medium | Max-heap, hold back last |  |
| 7 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium | Sort by start |  |
| 8 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | Three-phase scan |  |
| 9 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium | Sort by end, greedy |  |
| 10 | [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium | Sort by end |  |
| 11 | [Car Pooling](https://leetcode.com/problems/car-pooling/) | Medium | Sweep line / difference array |  |
| 12 | [Jump Game](https://leetcode.com/problems/jump-game/) | Medium | Farthest reach |  |
| 13 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium | BFS-like levels |  |
| 14 | [Gas Station](https://leetcode.com/problems/gas-station/) | Medium | Reset start on deficit |  |
| 15 | [Hand of Straights](https://leetcode.com/problems/hand-of-straights/) | Medium | Sorted counts |  |
| 16 | [Partition Labels](https://leetcode.com/problems/partition-labels/) | Medium | Last occurrence |  |
| 17 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | K-way merge |  |
| 18 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard | Two heaps |  |

## Phase 8 — Graphs (Advanced, \~6 days)

Goal: turn any "grid", "dependencies", "connections" or "cheapest route" story into a graph, pick the right traversal in one sentence (BFS for unweighted shortest path, Dijkstra for non-negative weights, topological sort for dependencies, union-find for merging groups), and code it from memory.

**Topics**

- [ ] Representations: adjacency list vs matrix; grids as implicit graphs (4 or 8 directions)
- [ ] DFS (recursive and iterative) and BFS; visited set; counting components
- [ ] Multi-source BFS (rotting oranges, distance to nearest)
- [ ] Reverse thinking: start from the border or the target (Pacific Atlantic, surrounded regions)
- [ ] Cycle detection: undirected (parent check or DSU) and directed (colours / recursion stack)
- [ ] Topological sort: Kahn's BFS with in-degrees, and DFS post-order
- [ ] Bipartite check with two-colouring
- [ ] Union-find with path compression and union by rank
- [ ] Dijkstra with a heap; Bellman–Ford / BFS with K-stop limit; 0-1 BFS
- [ ] Minimum spanning tree: Prim and Kruskal
- [ ] Expert-only: bridges and articulation points (Tarjan), Floyd–Warshall for all pairs

Explainers: [Tech Interview Handbook: graphs](https://www.techinterviewhandbook.org/algorithms/graph/) · [CP-Algorithms: Dijkstra](https://cp-algorithms.com/graph/dijkstra.html) · [CP-Algorithms: DSU](https://cp-algorithms.com/data_structures/disjoint_set_union.html) · [VisuAlgo: graph traversal](https://visualgo.net/en/dfsbfs)

**Problems**

| # | Problem | Level | Pattern | Status |
| --- | --- | --- | --- | --- |
| 1 | [Flood Fill](https://leetcode.com/problems/flood-fill/) | Easy | Grid DFS |  |
| 2 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | Count components |  |
| 3 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | DFS returning size |  |
| 4 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium | DFS + old→new map |  |
| 5 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | Multi-source BFS |  |
| 6 | [01 Matrix](https://leetcode.com/problems/01-matrix/) | Medium | Multi-source BFS |  |
| 7 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | Reverse DFS from borders |  |
| 8 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | Medium | Border DFS |  |
| 9 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Directed cycle / Kahn |  |
| 10 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | Topological order |  |
| 11 | [Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/) | Medium | Two-colouring |  |
| 12 | [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Medium | Union-find |  |
| 13 | [Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Medium | Union-find cycle |  |
| 14 | [Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Medium | Union-find on emails |  |
| 15 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium | Dijkstra |  |
| 16 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium | Bellman–Ford with K rounds |  |
| 17 | [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Medium | Dijkstra on a grid |  |
| 18 | [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Medium | Prim's MST |  |
| 19 | [Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard | BFS on wildcard buckets |  |
| 20 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard | Dijkstra / binary search + BFS |  |

Stretch: [Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network/) (Hard, Tarjan bridges).

## Phase 9 — Dynamic programming (Advanced, \~8 days)

Goal: for any DP problem, write the state ("dp\[i\] = best answer for the first i items"), the transition and the base case in words before coding; then go from memoised recursion to a bottom-up table to O(1)–O(n) space.

**Topics**

- [ ] Spotting DP: optimal / count / yes-no over choices with overlapping subproblems
- [ ] Top-down memoisation vs bottom-up tabulation; converting one to the other
- [ ] 1D DP: Fibonacci shape, house robber, decode ways
- [ ] Unbounded vs 0/1 knapsack; loop order decides combinations vs permutations
- [ ] Subsequence DP: LIS in O(n log n) with patience sorting
- [ ] 2D grid DP; space optimisation to one row
- [ ] Two-string DP: LCS, edit distance, interleaving
- [ ] Palindrome DP: expand around centre vs dp\[i\]\[j\]
- [ ] State machine DP (stock with cooldown / fee / K transactions)
- [ ] Interval DP (burst balloons, matrix-chain style)
- [ ] DP on trees (return a pair: take / skip)
- [ ] Bitmask DP for n ≤ 20 (subset states)

Explainers: [Tech Interview Handbook: dynamic programming](https://www.techinterviewhandbook.org/algorithms/dynamic-programming/) · [Striver's DP playlist (take U forward)](https://takeuforward.org/dynamic-programming/striver-dp-series-dynamic-programming-problems) · [CP-Algorithms: DP intro](https://cp-algorithms.com/dynamic_programming/intro-to-dp.html)

**Problems**

| # | Problem | Level | Pattern | Status |
| --- | --- | --- | --- | --- |
| 1 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | 1D, Fibonacci shape |  |
| 2 | [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) | Easy | 1D min |  |
| 3 | [House Robber](https://leetcode.com/problems/house-robber/) | Medium | Take / skip |  |
| 4 | [House Robber II](https://leetcode.com/problems/house-robber-ii/) | Medium | Circular: run twice |  |
| 5 | [Decode Ways](https://leetcode.com/problems/decode-ways/) | Medium | 1D counting |  |
| 6 | [Coin Change](https://leetcode.com/problems/coin-change/) | Medium | Unbounded knapsack, min |  |
| 7 | [Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Medium | Unbounded knapsack, count |  |
| 8 | [Word Break](https://leetcode.com/problems/word-break/) | Medium | Prefix DP + set |  |
| 9 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Medium | LIS, O(n log n) |  |
| 10 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Medium | 0/1 knapsack |  |
| 11 | [Target Sum](https://leetcode.com/problems/target-sum/) | Medium | 0/1 knapsack, count |  |
| 12 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | 2D grid |  |
| 13 | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Medium | 2D grid, one row |  |
| 14 | [Maximal Square](https://leetcode.com/problems/maximal-square/) | Medium | 2D min of neighbours |  |
| 15 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium | Expand around centre |  |
| 16 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Medium | Two strings |  |
| 17 | [Edit Distance](https://leetcode.com/problems/edit-distance/) | Medium | Two strings, 3 moves |  |
| 18 | [Interleaving String](https://leetcode.com/problems/interleaving-string/) | Medium | Two strings, boolean |  |
| 19 | [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | Medium | State machine |  |
| 20 | [House Robber III](https://leetcode.com/problems/house-robber-iii/) | Medium | Tree DP (take, skip) |  |
| 21 | [Partition to K Equal Sum Subsets](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/) | Medium | Bitmask DP |  |
| 22 | [Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | Hard | DFS + memo on a DAG |  |
| 23 | [Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) | Hard | Two strings, count |  |
| 24 | [Burst Balloons](https://leetcode.com/problems/burst-balloons/) | Hard | Interval DP, last to burst |  |

Stretch: [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) (Hard) and [Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/) (Hard, K transactions).

## Phase 10 — Expert: tries, range queries, bits, strings, design-style structures (Expert, \~5 days)

Goal: handle the problems that separate a hire from a strong hire, and the "design a data structure" questions backend teams favour (LRU and LFU caches, O(1) operations), which also feed straight into your LLD and system design rounds.

**Topics**

- [ ] Trie: insert, search, prefix search; trie of bits for max XOR
- [ ] Bit manipulation: x & (x−1), XOR tricks, masks, counting set bits
- [ ] Fenwick tree (BIT) for prefix sums with updates
- [ ] Segment tree: point update, range query; lazy propagation at the concept level
- [ ] Ordered map / sorted list (`sortedcontainers` in Python, TreeMap in Java) for calendar and interval problems
- [ ] String matching: KMP prefix function, Z-function, Rabin–Karp rolling hash
- [ ] Design structures: hash map + doubly linked list (LRU), frequency buckets (LFU), array + index map (O(1) random)
- [ ] Concurrency-flavoured follow-ups: what changes if many threads call `get` and `put` (locks, striping)

Explainers: [Tech Interview Handbook: trie](https://www.techinterviewhandbook.org/algorithms/trie/) · [binary](https://www.techinterviewhandbook.org/algorithms/binary/) · [CP-Algorithms: Fenwick tree](https://cp-algorithms.com/data_structures/fenwick.html) · [segment tree](https://cp-algorithms.com/data_structures/segment_tree.html) · [prefix function (KMP)](https://cp-algorithms.com/string/prefix-function.html) · [Z-function](https://cp-algorithms.com/string/z-function.html)

**Problems**

| # | Problem | Level | Pattern | Status |
| --- | --- | --- | --- | --- |
| 1 | [Single Number](https://leetcode.com/problems/single-number/) | Easy | XOR |  |
| 2 | [Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy | dp\[i\] = dp\[i >> 1\] + (i & 1) |  |
| 3 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | Code KMP for it |  |
| 4 | [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) | Medium | Add with XOR and carry |  |
| 5 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | Trie |  |
| 6 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | Trie + DFS for wildcards |  |
| 7 | [Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) | Medium | Bit trie |  |
| 8 | [Range Sum Query – Mutable](https://leetcode.com/problems/range-sum-query-mutable/) | Medium | Fenwick or segment tree |  |
| 9 | [My Calendar I](https://leetcode.com/problems/my-calendar-i/) | Medium | Ordered map |  |
| 10 | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium | Hash map + doubly linked list |  |
| 11 | [Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | Medium | Array + index map, swap-remove |  |
| 12 | [Snapshot Array](https://leetcode.com/problems/snapshot-array/) | Medium | Per-index history + binary search |  |
| 13 | [Design Twitter](https://leetcode.com/problems/design-twitter/) | Medium | Hash maps + K-way merge |  |
| 14 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard | Trie + grid backtracking |  |
| 15 | [Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) | Hard | Fenwick tree or merge sort |  |
| 16 | [Shortest Palindrome](https://leetcode.com/problems/shortest-palindrome/) | Hard | KMP prefix function |  |
| 17 | [Longest Duplicate Substring](https://leetcode.com/problems/longest-duplicate-substring/) | Hard | Binary search + rolling hash |  |
| 18 | [LFU Cache](https://leetcode.com/problems/lfu-cache/) | Hard | Frequency buckets + min-frequency pointer |  |

## Company-wise trends

Use this to pick which rows to redo in the 3 days before each interview. It is approximate: drawn from widely shared interview reports, not from sources opened for this doc, and teams vary. Companies come from your target list.

| Company | DSA rounds (approx.) | Patterns that come up most | Redo before the interview |
| --- | --- | --- | --- |
| Amazon (SDE II) | OA with 2 problems, then 2–3 coding rounds mixed with leadership principles | Arrays and hashing, trees, BFS on grids, heaps / top-K, LRU-style design | Number of Islands, Rotting Oranges, K Closest Points, Merge k Sorted Lists, LRU Cache, LCA of a Binary Tree |
| Microsoft (SE 2) | 2–3 coding rounds, mostly mediums, clean code valued | Linked lists, trees, strings, DP mediums | Reorder List, Copy List with Random Pointer, Serialize Tree, Longest Palindromic Substring, Edit Distance |
| Swiggy | 1–2 DSA rounds plus machine coding | Sliding window, graphs, DP, heaps | Minimum Window Substring, Course Schedule II, Coin Change, Task Scheduler |
| Eternal (Zomato / Blinkit / Hyperpure) | 1–2 DSA rounds, then LLD and system design | Arrays, hashing, intervals, trees | Merge Intervals, Subarray Sum Equals K, Binary Tree Right Side View, Top K Frequent |
| Zepto | 1 DSA round, fast-moving loop, machine coding | Hashing, heaps, greedy, two pointers | 3Sum, Reorganize String, Jump Game II, Car Pooling |
| Razorpay | Lighter DSA, heavier machine coding and LLD | Strings, hashing, stacks, design structures | Decode String, Time Based Key-Value Store, LRU Cache, Insert Delete GetRandom O(1) |
| PhonePe | 2 DSA rounds, often medium-hard | DP, graphs, binary search on the answer | Split Array Largest Sum, Cheapest Flights Within K Stops, Burst Balloons, Word Ladder |
| Cisco / ServiceNow / GCCs | OA + 1–2 coding rounds | Arrays, strings, linked lists, basic graphs | Phase 1, 2 and 4 tables end to end |
| Smaller startups (SigNoz, RudderStack, Hevo) | Often 1 practical coding round, sometimes take-home | Practical problems: parsing, rate limiting, caching, concurrency | LRU Cache, LFU Cache, Snapshot Array, Sliding Window Maximum |

Before each loop, check the latest reports on [LeetCode Discuss: interview experiences](https://leetcode.com/discuss/interview-experience) and the company's page on [GeeksforGeeks interview experiences](https://www.geeksforgeeks.org/company-interview-corner/), and note new patterns here.

## 6-week plan and definition of done

&#91;embedded content: 6-week DSA plan · 3 blocks, 3 gates\]

Gate 2 matters most: once a mock goes well, book real interviews and keep the plan running alongside them, since real rounds are practice too.

**Daily routine (about 2 hours)**

- 90 min: new problems from the current phase, in table order. Do easies in 10 minutes or skip them if they are obvious.
- 20 min: redo 2 rows from the revision queue, cold, without notes.
- 10 min: a one-line note per problem with the pattern and the trick ("prefix sum + map of sums seen").
- Weekends: one timed set of 3 unseen problems in 60 min from all phases so far; from week 3, one mock interview too.

**Revision schedule.** Redo every Needed hint or Revisit row after 1, 3, 7 and 21 days. Mark it Mastered only after the day-7 redo passes cold within the time box. In the 3 days before an interview, redo that company's row from Company-wise trends plus every Revisit row.

**Mock interviews**

- [interviewing.io](https://interviewing.io/): anonymous mock interviews with experienced engineers
- [Exponent](https://www.tryexponent.com/): peer-to-peer coding mocks
- A friend or ex-colleague on a shared editor with no autocomplete, told to interrupt with follow-ups

**Definition of done**

- [ ] Every row in Phases 1–9 has a status other than Not started, and at least 80% are Solved or Mastered
- [ ] Phase 10: LRU Cache, LFU Cache, Implement Trie and Range Sum Query – Mutable coded from memory
- [ ] From memory in under 5 minutes each: binary search, sliding window, BFS, DFS, topological sort, union-find, Dijkstra, top-K with a heap, trie
- [ ] Unseen medium: pattern named in 5 min and accepted in 25 min, 4 times out of 5
- [ ] Unseen hard: a workable approach in 15 min, 1 time out of 2
- [ ] Time and space stated for every solution without being asked
- [ ] 3 mocks passed, at least one on graphs or DP
- [ ] Gate 3 passed
