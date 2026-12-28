Programming Fundamentals is the first block of Section I, and the other code-based courses lean on it. The questions rarely ask for definitions. They show you a short fragment in C, C++, Java or Python and ask what it prints, why it is wrong, or which fix is right. The skill to train is **tracing**: running code by hand without guessing.

## Trace with a table, not in your head

Most wrong answers come from skipping a step. Write one column per variable and one row per loop pass.

```python
total = 0
for i in range(1, 6):
    if i % 2 == 0:
        continue
    total += i * i
print(total)
```

| i | i % 2 == 0? | total after the pass |
|---|---|---|
| 1 | no | 1 |
| 2 | yes, skipped | 1 |
| 3 | no | 10 |
| 4 | yes, skipped | 10 |
| 5 | no | 35 |

The output is 35. The table also protects you from the usual slip: `range(1, 6)` stops at 5, not 6.

## Integer division and type conversion

In C, C++ and Java, dividing two integers discards the fraction **before** the result is stored anywhere.

```cpp
int marks = 7, papers = 2;
double avg = marks / papers;            // 3.0, not 3.5
double ok  = (double) marks / papers;   // 3.5
```

Declaring `avg` as `double` does not help, because the division has already happened in integers. Convert one operand first. Python behaves differently: `/` always gives a float, and `//` rounds down, so `-7 // 2` is `-4` while C++ gives `-3`.

## Arrays, memory and addresses

An array sits in one continuous block. For a two-dimensional array stored row by row:

`address(m[r][c]) = base + (r × columns + c) × element size`

**Worked example.** `int m[4][5]` starts at address 1000 and an `int` takes 4 bytes. Where is `m[2][3]`? Skip two full rows of 5, then 3 more elements: 13 elements × 4 bytes = 52. The address is 1052. Note that the number of rows never appears in the formula.

Pointer arithmetic follows the same idea. If `p` points to an `int`, then `p + 2` moves two integers forward, which is 8 bytes, not 2.

## Passing values and references

| Situation | Does the caller see the change? |
|---|---|
| C++ parameter `int x` | No, the function has a copy |
| C++ parameter `int &x` | Yes, `x` is another name for the caller's variable |
| Java or Python: the function changes the object itself | Yes, both names refer to the same object |
| Java or Python: the function assigns a new object to the parameter | No, only the local name moves |

The last two rows cause the most confusion. In Python, `items.append(4)` inside a function is visible outside it. `items = [4]` is not.

## Recursion and the call stack

Every call gets its own frame. Code before the recursive call runs on the way down; code after it runs on the way back up.

```python
def show(n):
    if n == 0:
        return
    show(n - 1)
    print(n, end=" ")

show(3)      # prints 1 2 3
```

Move the `print` above the recursive call and the output becomes `3 2 1`. When you see recursion, first find the base case, then ask which side of the call the work is on.

## Dynamic memory and files

Memory obtained with `new` or `malloc` stays allocated until it is released. A server that forgets to release a small buffer on each request works in testing and fails after hours of traffic. In modern C++ the usual cure is a container such as `std::vector`, which frees its own memory.

The same thinking applies to files. If a log is larger than RAM, read it line by line and keep only the running count. Loading the whole file first is the design error the question is looking for.

## Mistakes that cost marks

- Reading `<=` as `<`, which changes the number of passes by one.
- Forgetting that an array of size `n` has a last index of `n - 1`.
- Mixing up `=` and `==` in C and C++ conditions.
- Assuming that strings compare by content with `==` in Java. Use `equals()`.
- Assuming a Python default argument such as `L=[]` is new on every call. It is created once.

## How to revise it in three sittings

1. Trace ten short fragments on paper, then run them and compare.
2. Rewrite two of your old lab programs in a second language from the allowed list. Differences in division, strings and references will stand out.
3. Take the questions below without running any code. For each miss, write the exact line where your trace went wrong.
