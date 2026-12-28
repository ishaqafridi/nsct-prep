Analysis of Algorithms is now a separate course in Section I, worth the same 10 per cent as any other. It asks three kinds of question: how fast is this, which technique fits, and what does this algorithm do on a small input. All three become manageable once you can count steps.

## Counting loops

```python
for i in range(n):
    for j in range(i):
        work()
```

The inner loop runs 0, 1, 2, … n-1 times. The sum is n(n-1)/2, so for n = 10 `work()` runs 45 times. Growth is Θ(n²). If the inner variable *doubles* each time, it contributes log n in place of n.

Loops one after another add, and the larger term wins. Nested loops multiply.

## Using growth to predict time

A Θ(n²) program takes 2 seconds for 10,000 records. How long for 40,000? The input is 4 times larger, so the time is about 4² = 16 times longer, or 32 seconds. For Θ(n log n) it would be slightly more than 4 times. This simple estimate answers many capacity questions.

| n | log₂ n | n log₂ n | n² |
|---|---|---|---|
| 1,000 | about 10 | about 10,000 | 1,000,000 |
| 1,000,000 | about 20 | about 20 million | 10¹² |

Remember the notation: **O** is an upper bound, **Ω** a lower bound, and **Θ** both. Saying that binary search is O(n) is true but not tight.

## Recurrences

For `T(n) = a T(n/b) + f(n)`, compare `f(n)` with `n^(log_b a)`.

| Recurrence | Result | Example |
|---|---|---|
| T(n/2) + 1 | Θ(log n) | Binary search |
| 2T(n/2) + n | Θ(n log n) | Merge sort |
| 2T(n/2) + 1 | Θ(n) | Visiting a balanced tree |
| T(n-1) + n | Θ(n²) | Quick sort, worst case |

If you forget the theorem, draw the recursion tree. Merge sort has log n levels, each costing n.

## Greedy or dynamic programming

A greedy algorithm takes the best immediate choice and never reconsiders. It is correct only for certain problems.

**Worked example.** Coins of 1, 3 and 4; make 6. Greedy takes 4, then 1, then 1: three coins. The best is 3 + 3: two coins. Greedy fails here. Dynamic programming succeeds because it computes the best answer for each amount from 0 to 6 and reuses those results.

Dynamic programming needs two properties: **overlapping subproblems** and **optimal substructure**. Naive recursive Fibonacci recomputes the same values and takes exponential time. Storing each value once makes the number of steps grow linearly with n.

### A small knapsack

Capacity 5; items (weight, value): (2, 3), (3, 4), (4, 5), (5, 6). The best choice is the first two: weight 5, value 7. Taking the single most valuable item gives only 6.

## Graph algorithms

| Task | Algorithm | Condition |
|---|---|---|
| Shortest path, equal weights | Breadth-first search | |
| Shortest path, non-negative weights | Dijkstra | No negative edges |
| Shortest path with negative edges | Bellman-Ford | Also detects negative cycles |
| All pairs | Floyd-Warshall | O(V³) |
| Minimum spanning tree | Prim or Kruskal | Undirected, connected |

**Worked example (Kruskal).** Edges: AB 1, BC 2, AC 3, CD 4, BD 5. Take AB and BC. Skip AC, which would form a cycle. Take CD. Four vertices need three edges, so stop. The total is 7.

A minimum spanning tree gives the cheapest way to connect *everything*. It does not give the shortest path between two particular points, and questions often test this difference.

## Sorting choices

- **Merge sort:** always Θ(n log n), stable, needs extra memory.
- **Quick sort:** fast on average, Θ(n²) with bad pivots, usually sorts in place.
- **Heap sort:** Θ(n log n) worst case, in place, not stable.
- **Insertion sort:** close to linear on nearly sorted data, and good for small arrays.

If a list is already sorted apart from two late entries, insertion sort is the sensible answer, even though its worst case is Θ(n²).

## String matching

The simple method may re-check up to m characters at each of n positions, so its worst case is O(nm). Knuth-Morris-Pratt uses information about the pattern to avoid moving backwards in the text, giving O(n + m).

## Complexity classes

**P** contains decision problems solvable in polynomial time. **NP** contains those whose proposed answers can be *checked* in polynomial time. NP does not mean "non-polynomial". NP-complete problems are the hardest in NP: a polynomial algorithm for one would give one for all. At work, recognising such a problem tells you to look for an approximation, a heuristic or a small enough input, not a perfect fast algorithm.

## Mistakes that cost marks

- Treating every nested loop as n², without checking how the inner variable changes.
- Using Dijkstra when an edge is negative.
- Trusting a greedy method without testing a small counterexample.

## How to revise it

Take ten old lab programs and write the growth rate beside each loop. Then solve one dynamic programming table by hand each day for a week: coins, knapsack, longest common subsequence. Seeing the table fill is what makes the method clear.
