<div align="center">

# DSA Series in Python

**A structured, actively maintained collection of Data Structures, Algorithms, and technical interview solutions written in pure Python — emphasizing iterative optimization from Brute Force to Optimal with explicit Big-O analysis.**

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Python Files](https://img.shields.io/badge/Solutions-130%20implemented-2EA44F)](./#complete-topic-index)
[![Commits](https://img.shields.io/badge/Commits-125-blue)](https://github.com/imharshmishra87/DSA-Series/commits/main)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero%20(Stdlib%20Only)-informational)](./#getting-started)
[![Status](https://img.shields.io/badge/Status-Actively%20Maintained-orange)](./#roadmap)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/harshmishra1514/)

[Overview](#overview) · [Highlights](#featured-solutions) · [Topic Index](#complete-topic-index) · [Structure](#repository-structure) · [Getting Started](#getting-started) · [Roadmap](#roadmap) · [Contributing](#contributing)

</div>

---

## Overview

**DSA Series** is my open-source engineering log and interview-preparation repository built in **pure Python (standard library only)**. Rather than collecting isolated one-liners, each module documents how a problem evolves from an intuitive baseline to an efficient solution — covering algorithmic intuition, data structure trade-offs, and time/space complexity.

The repository currently spans **13 topic folders plus core foundations** (**132 Python files**, **130 non-empty implementations**, ~**5,000 lines of code**, and **125 commits** between September and December 2026).

### Why This Repository Stands Out

- **Optimization Mindset:** Many solutions pair **Brute Force → Better → Optimal** implementations side by side (e.g., `O(n²)` → `O(n log n)` → `O(n)`), demonstrating clear trade-off reasoning.
- **Explicit Complexity Analysis:** Scripts annotate step-by-step algorithm walkthroughs alongside Big-O time and space complexities.
- **Data Structures from Scratch:** Custom implementations of Singly Linked Lists, Doubly Linked Lists, Stacks, Queues, Min-Stack, Queue-using-Stacks, Stack-using-Queues, and binary min-heap helpers (`heapify_up` / `heapify_down`).
- **Interview & Contest Ready:** Dedicated folders for company-specific prep (`DeltaX-InterviewPrep/`), LeetCode Problems of the Day (`POTD/`), and contest problems (`leetcodecontest/`).
- **Zero External Dependencies:** Every script runs standalone with Python 3.11+ using only the standard library (`typing`, `heapq`, `collections`, `math`, `statistics`).

---

## Problem-Solving Approach

```mermaid
flowchart LR
    A["Understand Problem & Constraints"] --> B["Brute Force Baseline"]
    B --> C["Identify Bottlenecks"]
    C --> D["Better / Intermediate Approach"]
    D --> E["Optimal Solution"]
    E --> F["Big-O Time & Space Analysis"]
```

---

## Repository at a Glance

| Category | Directory / Location | Files | Key Patterns & Concepts |
| --- | --- | :---: | --- |
| **Arrays & Searching** | [`array_problems/`](./array_problems) | 35 | Two pointers, hashing, prefix sums, binary search & bounds, rotated sorted arrays, k-sum |
| **Singly Linked Lists** | [`linklist/`](./linklist) | 17 | Floyd's cycle detection, reversal, merging K lists (min-heap), two-pointer traversal, custom design |
| **Core Foundations** | [Root directory](./) | 17* | Basic math, digit manipulation, hashing, frequency maps, recursion fundamentals |
| **Backtracking & Recursion** | [`advanced_recurssion.py/`](./advanced_recurssion.py) | 15* | N-Queens, Sudoku Solver, Rat in a Maze, subsets, combinations, string/parentheses generation |
| **Stacks** | [`stack/`](./stack) | 9 | Monotonic stack, valid parentheses, Min-Stack, asteroid collision, array/DLL/queue-backed stacks |
| **Bit Manipulation** | [`BitManipulation/`](./BitManipulation) | 7 | XOR techniques, bit flips, binary conversion, power set generation, single number variants |
| **Doubly Linked Lists** | [`DoublyLinklist/`](./DoublyLinklist) | 7 | Insertion, deletion, reversal, duplicate removal, pair sum, occurrence deletion |
| **Company Interview Prep** | [`DeltaX-InterviewPrep/`](./DeltaX-InterviewPrep) | 6 | Inversion count (merge sort), K largest (custom min-heap), equilibrium index, array permutations |
| **Sorting Algorithms** | [`sorting_algo/`](./sorting_algo) | 5 | Bubble, Selection, Insertion, Merge Sort, and Quick Sort |
| **2D Matrices** | [`2D_Matrix/`](./2D_Matrix) | 4 | Spiral traversal, in-place rotation, set matrix zeroes, matrix operations |
| **Problem of the Day** | [`POTD/`](./POTD) | 4 | Daily algorithmic challenges & early data structure experiments (incl. Segment Tree WIP) |
| **Queues** | [`queue/`](./queue) | 3 | Array-backed queue, DLL-backed queue, queue implemented using stacks |
| **Sliding Window** | [`slidingWindow/`](./slidingWindow) | 2* | Variable-size window with hash map (longest unique substring) & WIP stub |
| **LeetCode Contests** | [`leetcodecontest/`](./leetcodecontest) | 1 | Greedy optimization & digit reordering |

> \*Total: **132 `.py` files** (**130 non-empty**, **2 empty placeholders**: root `queue_implementation.py` and `advanced_recurssion.py/valid_sudoku.py`; `slidingWindow/fruitbasket.py` and `POTD/segmentation_tree.py` are marked work-in-progress below).

---

## Featured Solutions

A snapshot of representative problems highlighting progressive optimization and core algorithmic techniques:

| Problem | File | Technique | Complexity (Optimal / Highlighted) |
| --- | --- | --- | --- |
| **Longest Consecutive Sequence** (LC 128) | [`longestsequence.py`](./array_problems/longestsequence.py) | Naive `O(n²)` → Sort `O(n log n)` → Hash Set start-point check | `O(n)` time, `O(n)` space |
| **Linked List Cycle Detection** (LC 141) | [`checkcycle.py`](./linklist/checkcycle.py) | Hash Map → Hash Set → Floyd's Tortoise & Hare | `O(n)` time, `O(1)` space |
| **Merge K Sorted Lists** (LC 23) | [`mergeKlist.py`](./linklist/mergeKlist.py) | Min-Heap (`heapq`) with dummy head pointer | `O(N log k)` time, `O(k)` space |
| **N-Queens** | [`NQueens.py`](./advanced_recurssion.py/NQueens.py) | Backtracking with row & diagonal lookup arrays (`r + c`, `n - 1 + c - r`) | Eliminates linear board scans per placement |
| **Sudoku Solver** | [`sudoku.py`](./advanced_recurssion.py/sudoku.py) | Recursive backtracking with constraint checks | Backtracking search over empty cells |
| **Inversion Count** | [`inversion.py`](./DeltaX-InterviewPrep/inversion.py) | Brute force `O(n²)` → Divide & Conquer (Merge Sort) | `O(n log n)` time |
| **K Largest Elements** | [`klargestelement.py`](./DeltaX-InterviewPrep/klargestelement.py) | Custom min-heap (`heapify_up` / `heapify_down`) + `heapq` comparison | `O(n log k)` heap-based selection |
| **Next Greater Element** | [`nextgreaterele.py`](./stack/nextgreaterele.py) | Brute force `O(n²)` → Monotonic Stack | `O(n)` time, `O(n)` space |
| **Min Stack** | [`minstack.py`](./stack/minstack.py) | Value + running-minimum pair storage per stack frame | `O(1)` push, pop, top, `getmin` |
| **Longest Substring Without Repeating Characters** | [`longest_substring.py`](./slidingWindow/longest_substring.py) | Brute force → Sliding Window + last-seen index map | `O(n)` time |
| **Rotate Matrix (In-Place)** | [`rotatematrix.py`](./2D_Matrix/rotatematrix.py) | Extra matrix `O(n²)` space → Transpose & reverse in-place | `O(n²)` time, `O(1)` space |
| **Set Matrix Zeroes** | [`setmatrixzero.py`](./2D_Matrix/setmatrixzero.py) | Sentinel brute force → Row/column tracking arrays | `O(m·n)` time, `O(m + n)` space |
| **Single Number** (LC 136) | [`single_number_le136.py`](./BitManipulation/single_number_le136.py) | Frequency hash map → Bitwise XOR cancellation | `O(n)` time, `O(1)` space |
| **Minimum Moves to Equal Array Elements II** | [`minimum_op.py`](./POTD/minimum_op.py) | Median-distance minimization (two implementations) | `O(n log n)` time |

---

## Complete Topic Index

Expand any section below to browse every file in the repository.

<details>
<summary><strong>Arrays, Hashing & Binary Search (35 files) — <code>array_problems/</code></strong></summary>

- **Array Manipulation & Fundamentals:** `largest_element.py`, `second_largest.py`, `sorted_array.py`, `remove_duplicates.py`, `rotate_array.py`, `endzeroes.py`, `mergearrays.py`, `rearrange_array.py` (LC 2149), `maxconsecutives.py`, `missing_number.py`, `check_duplicates.py`, `setmismatch.py`, `smallerNums.py`, `angram.py`, `trials.py`
- **Subarrays, Prefix & Greedy:** `subarray.py`, `subarray_product.py`, `stocks.py` (LC 121), `longestsequence.py` (LC 128), `get_sum.py`
- **N-Sum & Two Pointers:** `two_sum.py`, `three_sum.py`, `foursum.py`, `nsum.py`
- **Linear & Binary Search:** `linear_search.py`, `binary_search.py`, `bounds.py`, `floor_ciel.py`, `searchInsert.py`, `firstandlast.py`, `count_occurrence.py`, `findelementsorted.py`, `findmin.py`, `sqrt.py`, `median_sortedarrays.py`

</details>

<details>
<summary><strong>Singly Linked Lists (17 files) — <code>linklist/</code></strong></summary>

- **Core Operations & Design:** `design_linklist.py`, `traverse.py`, `insertion.py`, `deletion.py`, `sumofnodes.py`
- **Two Pointers & Cycles:** `midlinklist.py` (LC 876), `checkcycle.py` (LC 141), `cyclebegin.py`, `lengthloop.py`, `removeNnode.py`, `intersection.py`, `palindrome.py`
- **Structural Transformations & Merging:** `reverseLink.py`, `arrangeindex.py`, `swapnodes.py`, `mergelist.py`, `mergeKlist.py` (Min-Heap)

</details>

<details>
<summary><strong>Doubly Linked Lists (7 files) — <code>DoublyLinklist/</code></strong></summary>

- `traverse.py`, `insertion.py`, `deletion.py`, `reverse.py`, `deletealloccurrence.py`, `removeduplicates.py`, `twosumlink.py`

</details>

<details>
<summary><strong>Stacks & Queues (12 files) — <code>stack/</code> & <code>queue/</code></strong></summary>

- **`stack/` (9 files):** `stack_implementation.py`, `stackUsingdll.py`, `stackUsingqueue.py`, `dequeue.py`, `minstack.py`, `validparenthesis.py`, `nextgreaterele.py`, `nextgreaterII.py`, `asteroids.py`
- **`queue/` (3 files):** `queue_implementation.py`, `queueusingdll.py`, `queueUsingstack.py`

</details>

<details>
<summary><strong>Advanced Recursion & Backtracking (15 files) — <code>advanced_recurssion.py/</code></strong></summary>

- **Subsequences & Subsets:** `subsequence.py`, `subsequenceKsum.py`, `checksubsequenceKsum.py`, `countsubsequence.py`, `subsetSum.py`
- **Combinations & Generation:** `combination_sum.py`, `combination_sumII.py`, `combinationSUMIII.py`, `generatebinary.py`, `generate_parenthesis.py`, `letterCombination.py`
- **Constraint Satisfaction & Grid Search:** `NQueens.py`, `sudoku.py`, `ratInMaze.py`, `valid_sudoku.py` *(empty placeholder)*

</details>

<details>
<summary><strong>Bit Manipulation (7 files) — <code>BitManipulation/</code></strong></summary>

- `basics.py`, `binary_conversion.py`, `setbits.py`, `bitflips_le2220.py` (LC 2220), `powerset_le78.py` (LC 78), `single_number_le136.py` (LC 136), `single_number_le137.py` (LC 137)

</details>

<details>
<summary><strong>Sorting Algorithms (5 files) — <code>sorting_algo/</code></strong></summary>

- **Elementary Sorts:** `bubble_sort.py`, `insertion_sort.py`, `selection_sort.py`
- **Divide & Conquer:** `merge_sort.py`, `quicksort.py`

</details>

<details>
<summary><strong>2D Matrices (4 files) — <code>2D_Matrix/</code></strong></summary>

- `matrix.py`, `rotatematrix.py`, `setmatrixzero.py`, `spiral_matrix.py`

</details>

<details>
<summary><strong>Sliding Window, POTD & Contests (7 files)</strong></summary>

- **`slidingWindow/` (2 files):** `longest_substring.py`, `fruitbasket.py` *(WIP stub)*
- **`POTD/` (4 files):** `SubarrayDistinct.py`, `sumofsquare.py`, `minimum_op.py`, `segmentation_tree.py` *(WIP skeleton)*
- **`leetcodecontest/` (1 file):** `maximize_sum.py`

</details>

<details>
<summary><strong>DeltaX Interview Preparation (6 files) — <code>DeltaX-InterviewPrep/</code></strong></summary>

- `Equilbriumindex.py`, `inversion.py`, `klargestelement.py`, `mergeSortedarrays.py`, `missingnum.py`, `twoarraypermutation.py`

</details>

<details>
<summary><strong>Core Math, Hashing & Recursion Foundations (17 files) — Root Directory</strong></summary>

- **Math & Digits:** `extract_digits.py`, `count_numbers.py`, `armstrong.py`, `palindrome.py`, `factors.py`, `triplet.py`
- **Hashing:** `hashing.py`, `char_hashing.py`, `hash_map.py`
- **Recursion Fundamentals:** `recurssion.py`, `functional_recursion.py`, `parameter_recursion.py`, `factorial.py`, `fibonnaci.py`, `reverse_array_recursion.py`, `string_palindrome.py`
- **Placeholder:** `queue_implementation.py` *(empty; active implementation lives in `queue/queue_implementation.py`)*

</details>

---

## Repository Structure

```text
DSA-Series/
├── 2D_Matrix/                # Matrix traversal, rotation, and zero-setting
├── BitManipulation/          # XOR tricks, bit flips, power sets, binary conversion
├── DeltaX-InterviewPrep/     # Targeted company interview prep & custom min-heap
├── DoublyLinklist/           # Doubly linked list CRUD & pointer problems
├── POTD/                     # LeetCode Problem of the Day solutions
├── advanced_recurssion.py/   # Backtracking (N-Queens, Sudoku, Rat in a Maze, combinations)
├── array_problems/           # Arrays, hashing, two pointers, k-sum & binary search
├── leetcodecontest/          # Weekly/biweekly contest solutions
├── linklist/                 # Singly linked list design, cycles & k-way merge
├── queue/                    # Queue implementations (list, DLL, two stacks)
├── slidingWindow/            # Sliding window pattern problems
├── sorting_algo/             # Classic & divide-and-conquer sorting algorithms
├── stack/                    # Stack implementations & monotonic stack problems
├── *.py                      # Core math, hashing & recursion fundamentals
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites

- **Python 3.11+** (earlier Python 3.9+ versions work for most scripts that use built-in generic type hints such as `list[int]`).
- No third-party packages required.

### Clone & Run Any Solution

```bash
# Clone the repository
git clone https://github.com/imharshmishra87/DSA-Series.git
cd DSA-Series

# Run any standalone script directly
python3 array_problems/longestsequence.py
python3 advanced_recurssion.py/NQueens.py
python3 linklist/mergeKlist.py
python3 stack/nextgreaterele.py
```

---

## Roadmap

### Completed & Active Foundations
- [x] Math, hashing, and recursion fundamentals
- [x] Sorting algorithms (Bubble, Selection, Insertion, Merge Sort, Quick Sort)
- [x] Arrays, two pointers, prefix techniques, and binary search
- [x] 2D Matrices and Bit Manipulation
- [x] Singly & Doubly Linked Lists
- [x] Stacks, Queues, and Monotonic Stack patterns
- [x] Backtracking & advanced recursion (N-Queens, Sudoku, Rat in a Maze, Combinations)
- [x] Targeted interview preparation (`DeltaX-InterviewPrep/`) and contest practice

### In Progress & Planned
- [ ] Expand **Sliding Window** (`slidingWindow/fruitbasket.py` and fixed/variable window patterns)
- [ ] Finish **Segment Tree** (`POTD/segmentation_tree.py`) and **Valid Sudoku** (`advanced_recurssion.py/valid_sudoku.py`)
- [ ] Add **Greedy Algorithms**, **Binary Trees & BSTs**, **Heaps & Priority Queues**, **Tries**, **Graphs (BFS/DFS/Shortest Paths)**, and **Dynamic Programming**
- [ ] Add automated `pytest` unit tests and a GitHub Actions workflow for continuous verification
- [ ] Clean up legacy empty placeholders and normalize directory naming (`advanced_recurssion.py/` → `advanced_recursion/`)

---

## Contributing

Contributions, alternative optimal approaches, and complexity-analysis improvements are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/your-topic-problem`)
3. Add your solution inside the appropriate topic folder with:
   - Clear function/class naming and Python type hints
   - Brief problem statement or approach notes
   - Time and space complexity comments (and brute-force → optimal variants when helpful)
4. Commit with a clear message (`git commit -m "feat: add solution for <problem>"`)
5. Open a Pull Request

---

## Author

**Harsh Mishra** — [GitHub (@imharshmishra87)](https://github.com/imharshmishra87) · [LinkedIn](https://www.linkedin.com/in/harshmishra1514/)

If you find this repository helpful for interview prep or algorithm study, feel free to give it a star or open an issue to discuss approaches.
