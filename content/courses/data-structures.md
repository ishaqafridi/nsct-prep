Data Structures appears in Section I as its own course, next to Analysis of Algorithms. This block is about choosing a structure and following what happens inside it after each operation. In 2026 the combined "Data Structures & Algorithms" area was among the three weakest nationally, at roughly 39 to 40 per cent.

## Costs worth knowing by heart

| Structure | Find by key | Insert | Notes |
|---|---|---|---|
| Unsorted array | O(n) | O(1) at the end | Direct access by index is O(1) |
| Sorted array | O(log n) | O(n) | Elements must shift |
| Linked list | O(n) | O(1) at a known node | Finding the node is the slow part |
| Hash table | O(1) average | O(1) average | O(n) in the worst case, no ordering |
| Balanced search tree | O(log n) | O(log n) | Keeps keys in order |
| Binary heap | O(n) | O(log n) | Reading the min or max is O(1) |

Two entries explain most design questions. A hash table is fast but unordered. A balanced tree is slightly slower but can answer "all bookings between 2 pm and 5 pm".

## Stacks and postfix evaluation

Push numbers. On an operator, pop two values, apply it, and push the result. The value popped **first** is the right-hand operand.

**Worked example.** `6 2 3 + * 4 -`

| Read | Stack afterwards |
|---|---|
| 6, 2, 3 | 6 2 3 |
| + | 6 5 |
| * | 30 |
| 4 | 30 4 |
| - | 26 |

## Circular queues

With an array of size `n`, where `front` and `rear` are the indexes of the first and last items, the number of items in a non-empty queue is `(rear - front + n) mod n + 1`. For `n = 5`, `front = 3`, `rear = 1`, that is `(1 - 3 + 5) mod 5 + 1 = 4`. You can check by listing the used slots: 3, 4, 0, 1.

## Hashing with linear probing

Table size 7, `h(k) = k mod 7`, insert 10, 17, 24. All three hash to 3. The first takes slot 3, the second moves to 4, the third to 5. This run of filled slots is called **primary clustering**, and it is why performance falls as the table fills. Deleting 17 by simply emptying slot 4 would break the search for 24, so a "deleted" marker is needed.

## Trees

- **In-order** traversal of a binary search tree gives sorted keys.
- **Pre-order** visits the root first, which is useful for copying a tree.
- **Post-order** visits children first, which is useful for deleting a tree.

A binary search tree is only as good as its shape. Insert 1, 2, 3, … 1000 in that order and every node hangs to the right. Finding 1000 then takes 1000 comparisons, exactly like a linked list. AVL and red-black trees rotate nodes to keep the height near log₂ n, about 10 levels here.

## Heaps in an array

For zero-based index `i`, the children are at `2i + 1` and `2i + 2`, and the parent is at `(i - 1) / 2` using integer division.

**Worked example.** Insert 45 into the max-heap `[50, 30, 40, 10, 20]`. Put 45 at index 5. Its parent is index 2, holding 40. Since 45 > 40, swap. The next parent is 50, so stop. The result is `[50, 30, 45, 10, 20, 40]`.

A heap is not a sorted array. Only the root is guaranteed to be in its final position.

## Graph storage

A matrix for V vertices always needs V² cells. A list needs space proportional to V + E. For 10,000 junctions and 20,000 two-way roads, a matrix has 100 million cells, while the lists hold 40,000 entries. Real road, social and dependency networks are sparse, so lists usually win. A matrix makes sense when the graph is dense or you constantly ask "is there an edge from u to v?".

## A classic linked list defect

```c
while (p != NULL) {
    free(p);
    p = p->next;     // reads memory that was just released
}
```

Save the next address first: `next = p->next; free(p); p = next;`. Questions about lists often come down to the order of two lines like these.

## Mistakes that cost marks

- Quoting O(1) for a hash table without the words "on average".
- Reversing the operands of `-` or `/` in postfix evaluation.
- Mixing height counted in edges with height counted in nodes. Read the question.
- Assuming that every binary tree is a binary *search* tree.

## How to revise it

Take one structure per day. Draw it empty, apply eight operations by hand, then check with a short program. Finish each day by naming one real task for which that structure is the *wrong* choice, and say why.
