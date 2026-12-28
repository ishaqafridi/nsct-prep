The Artificial Intelligence course in Section I is broader than machine learning. The HEC outline gives a large share to **search**: informed and uninformed methods, heuristics, local search, minimax and alpha-beta pruning. Students who revise only neural networks miss much of the block.

## Uninformed search

| Method | Expands | Shortest path? | Main weakness |
|---|---|---|---|
| Breadth-first | Shallowest node | Yes, if every step costs the same | Memory |
| Depth-first | Deepest node | No | May follow a very long branch |
| Uniform-cost | Cheapest path so far | Yes, for non-negative step costs that do not shrink to zero | Explores in all directions |
| Iterative deepening | Depth-first with a growing limit | Yes, if every step costs the same | Repeats the upper levels |

## A* and heuristics

A* expands the node with the smallest `f(n) = g(n) + h(n)`: the cost so far plus the estimated cost to go.

**Worked example.** The open list holds:

| Node | g | h | f |
|---|---|---|---|
| A | 4 | 5 | 9 |
| B | 6 | 2 | 8 |
| C | 3 | 7 | 10 |

A* expands B. Greedy best-first search would also pick B, because it has the lowest `h`. Uniform-cost search would pick C, because it has the lowest `g`. The same table can therefore test three algorithms.

A heuristic is **admissible** if it never overestimates the true remaining cost. Straight-line distance is admissible for road travel in kilometres, since no road is shorter than a straight line. If a heuristic overestimates, A* may still find a route, but it can no longer promise the cheapest one.

## Minimax and alpha-beta

MAX chooses the largest value and MIN the smallest. Suppose MAX has three moves and MIN can reply with these outcomes:

- Move 1: 3, 12, 8. MIN picks 3.
- Move 2: 2, 4, 6. MIN picks 2.
- Move 3: 14, 5, 2. MIN picks 2.

MAX picks move 1, worth 3. Now apply alpha-beta from left to right. After move 1, MAX is sure of at least 3. In move 2 the first reply is 2, so the move can be worth at most 2, and the replies 4 and 6 need not be examined. Pruning saves work and **never changes the answer** at the root.

## Local search

Hill climbing keeps only the current state and moves to a better neighbour. It is light on memory, but it can stop at a local maximum. Random restarts or simulated annealing, which sometimes accepts a worse move, help it escape. Local search suits problems such as timetabling, where only the final arrangement matters and not the path to it.

## Knowledge and early systems

The outline names historical case studies: General Problem Solver, ELIZA, STUDENT and Macsyma. Know the idea behind each. ELIZA matched patterns in text and gave scripted replies without understanding them. General Problem Solver tried to reduce the difference between the current state and the goal. STUDENT solved algebra word problems, and Macsyma did symbolic mathematics.

## Learning from examples

A perceptron adds its weighted inputs and applies a threshold. With weights 0.5 and -0.4, bias 0.1 and inputs (1, 1), the sum is 0.5 - 0.4 + 0.1 = 0.2. Since this is above zero, the output is 1. A single perceptron can only separate classes with a straight line, which is why it cannot learn XOR.

### Reading a confusion matrix

A clinic screens 1,000 people, of whom 50 have a disease. The model flags 60 people, and 40 of them really have it.

- Precision = 40 / 60 ≈ 0.67. Of those flagged, how many are ill?
- Recall = 40 / 50 = 0.80. Of those ill, how many were flagged?
- Accuracy = (40 + 930) / 1000 = 0.97.

Accuracy looks excellent, yet ten sick people were missed. When missing a case is costly, judge by recall. When a false alarm is costly, precision matters more.

### Data leakage

If you scale features using the mean of the **whole** dataset and then split it, information from the test set has reached the training process. Split first, fit the scaler on the training part, then apply it to the test part. This defect is easy to overlook in AI-generated notebooks, and the 2027 framework says some questions will ask you to check AI-generated work.

## Mistakes that cost marks

- Confusing `g` (already paid) with `h` (estimated).
- Believing that alpha-beta gives a different result from minimax.
- Choosing the model with the highest accuracy on imbalanced data.
- Judging overfitting from training results alone. You need a validation or test result to see it.

## How to revise it

Draw one small weighted graph and run breadth-first, uniform-cost and A* on it, writing the open list at every step. Then draw a three-level game tree and mark which leaves alpha-beta skips. Those two pages of work are worth more than reading another chapter.
