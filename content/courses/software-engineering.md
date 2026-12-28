Software Engineering is mostly judgement, with a little arithmetic. Questions describe a project and ask which process, test, diagram or decision fits. Read the scenario for its **constraint**: unclear requirements, strict regulation, a deadline, or a defect that keeps coming back. The constraint usually decides the answer.

## Choosing a process model

| Situation | Reasonable choice | Reason |
|---|---|---|
| Requirements stable and fully known, formal approval needed | Waterfall or V-model | Each stage can be reviewed and signed off |
| Requirements unclear, users available | Agile, such as Scrum | Early feedback corrects mistakes cheaply |
| High technical risk | Spiral | Each cycle begins with risk analysis |
| Steady flow of small support tasks | Kanban | Limits work in progress, no fixed sprint |

"Agile means no documentation" and "waterfall is always outdated" are both distractors.

## Requirements

A functional requirement says **what** the system does: "a student can download a fee voucher". A non-functional requirement says **how well**: "the voucher appears within 3 seconds for 95% of requests". A good requirement can be tested. "The system shall be user-friendly" cannot, until you attach a measure such as "a new user completes admission in under 10 minutes".

## Planning arithmetic

**Velocity.** 240 story points remain and the team completes 30 per two-week sprint. That is 240 ÷ 30 = 8 sprints, or 16 weeks.

**Critical path.** Task A takes 3 days. B (5 days) and C (2 days) both need A. D (4 days) needs B and C.

- Path A-B-D: 3 + 5 + 4 = 12 days
- Path A-C-D: 3 + 2 + 4 = 9 days

The project takes 12 days, the *longest* path. C has 3 days of slack. Adding people to C would not finish the project any sooner.

**Risk exposure** = probability × impact. A 30% chance of losing Rs 500,000 has an exposure of Rs 150,000, which outranks a 60% chance of losing Rs 100,000 (Rs 60,000). The most likely risk is not always the most serious.

## Testing

| Level | Question it answers |
|---|---|
| Unit | Does this function work alone? |
| Integration | Do these modules work together? |
| System | Does the whole product meet its specification? |
| Acceptance | Does the customer agree it solves the problem? |
| Regression | Did today's change break something that used to work? |

**Boundary values.** For a field that accepts 18 to 60, test 17, 18, 60 and 61. Off-by-one errors hide at the edges.

**Coverage.** Consider:

```java
if (isMember && total > 1000) applyDiscount();
if (hasVoucher) applyVoucher();
```

Two tests can cover every branch: one in which both conditions are true and one in which both are false. Covering every *path* needs four tests, because the two decisions are independent. Full coverage still does not prove the code correct. It shows that lines were executed, not that the results were checked.

## Design quality

Aim for **low coupling** and **high cohesion**. A quick test is to ask how many files must change when one rule changes. If a new tax rate means editing six classes, the rule is scattered.

Know a few patterns by the problem they solve:

- **Observer:** many parts must react when one thing changes.
- **Strategy:** an algorithm must be swappable at run time.
- **Factory:** the caller should not know which concrete class is created.
- **Adapter:** an existing class has the wrong interface.
- **Singleton:** exactly one instance is needed. It is easy to overuse, and it makes testing harder.

## UML in one line each

Use-case diagrams show who uses the system and for what. Class diagrams show structure. Sequence diagrams show messages in time order. Activity diagrams show workflow. State diagrams show the life of one object, such as an order moving from placed to paid to shipped.

## Version control and change

Work on a branch, open a review, let automated tests run, then merge. If a fix in one place breaks another, the lasting remedy is an automated regression suite that runs on every change, not a promise to be more careful. Configuration management also covers knowing exactly which version is running in production.

## Mistakes that cost marks

- Confusing **verification** (did we build it right?) with **validation** (did we build the right thing?).
- Adding the durations of parallel tasks together.
- Believing that adding people to a late project always speeds it up. New members need time from the existing ones.

## How to revise it

Use your own final year project as the case study. Write five requirements, two of them non-functional with numbers. Draw one sequence diagram, find the critical path of the remaining work, and list three risks with their exposure. You will revise the course and improve the project together.
