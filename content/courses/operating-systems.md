Operating Systems had the **lowest** national average of any area in NSCT 2026: 33.8 per cent. That makes it a good place to gain marks. Many questions follow a small number of patterns, and each can be solved with a drawing: a timeline, a frame table or a resource table.

## Scheduling: draw the timeline

- Turnaround time = completion - arrival
- Waiting time = turnaround - CPU burst

**Worked example.** P1, P2 and P3 arrive at time 0 with bursts of 5, 3 and 1. Round Robin, quantum 2.

| Time | 0-2 | 2-4 | 4-5 | 5-7 | 7-8 | 8-9 |
|---|---|---|---|---|---|---|
| Runs | P1 | P2 | P3 | P1 | P2 | P1 |

Completion times are P1 = 9, P2 = 8 and P3 = 5. Average turnaround = (9 + 8 + 5) / 3 ≈ 7.33. Waiting times are 4, 5 and 4.

| Algorithm | Strength | Weakness |
|---|---|---|
| First come, first served | Simple | Short jobs wait behind a long one |
| Shortest job first | Lowest average waiting time when all jobs are available together | Long jobs may starve; burst length must be estimated |
| Round Robin | Good response time | A very small quantum wastes time on switching |
| Priority | Urgent work first | Starvation, cured by ageing |

## Synchronisation

`counter++` looks like one step but is three: load, add, store. If two threads load the same value, one update is lost. Two threads that each add 1,000 times without a lock can finish below 2,000, and the result may differ from run to run. The cure is to make the three steps indivisible, using a mutex or an atomic operation.

A **mutex** protects a critical section and is released by the thread that took it. A **counting semaphore** tracks a number of identical resources, such as 10 database connections.

## Deadlock

Four conditions must hold together: mutual exclusion, hold and wait, no preemption, and circular wait. Break any one and deadlock is impossible.

The usual workplace case: one thread locks account A then B, while another locks B then A. The simplest cure is a **global lock order**, for example always locking the lower account number first. That removes circular wait.

### Banker's algorithm

There are 10 units in total and 3 are free.

| Process | Allocated | Maximum | Need |
|---|---|---|---|
| P1 | 3 | 9 | 6 |
| P2 | 2 | 4 | 2 |
| P3 | 2 | 7 | 5 |

With 3 free, only P2 can finish. It returns its 2 units, giving 5 free. P3 can now finish, giving 7. Then P1 can finish. The state is **safe**, with the sequence P2, P3, P1. An *unsafe* state is not necessarily deadlocked; it means that deadlock can no longer be ruled out.

## Paging

Page offset bits come from the page size: 4 KB = 2¹² bytes, so 12 bits. The remaining bits of the logical address give the page number.

**Worked example.** With 1,000-byte pages for easy arithmetic, logical address 2,350 is page 2, offset 350. If page 2 is in frame 5, the physical address is 5 × 1,000 + 350 = 5,350.

### Effective access time

A TLB lookup takes 10 ns, memory takes 100 ns, and the hit ratio is 90%.

- Hit: 10 + 100 = 110 ns
- Miss: 10 + 100 + 100 = 210 ns, because the page table is read first
- Average: 0.9 × 110 + 0.1 × 210 = 120 ns

### Page replacement

FIFO removes the page that has been in memory longest. LRU removes the page not used for the longest time. Optimal removes the page that will be needed furthest in the future; it cannot be built in practice, but serves as a benchmark. With FIFO, adding frames can sometimes *increase* faults, which is known as Belady's anomaly.

**Thrashing** occurs when processes have too few frames and spend their time paging. The sign is low CPU use together with heavy disk activity. Starting more processes makes it worse. Reduce the number of active processes or add memory.

## Processes and threads

Threads of one process share its memory and open files, but each has its own stack and registers. Creating a thread is cheaper, but one faulty thread can crash the whole process. For CPU-heavy work, more threads than cores brings little gain, and the extra switching can slow it down. For work that mostly waits on disk or network, more threads than cores can be sensible.

## Mistakes that cost marks

- Computing waiting time without subtracting the arrival time.
- Forgetting the second memory access on a TLB miss.
- Counting only new processes after `fork()`. Two calls in a row give four processes, including the original.
- Saying that an unsafe state *is* a deadlock.

## How to revise it

Spend four days: scheduling, synchronisation and deadlock, paging, then file systems and disk scheduling. On each day, solve five numeric problems on paper before reading any theory. With a national average this low, steady practice here can lift your total more quickly than polishing a strong subject.
