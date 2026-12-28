Database Systems rewards careful reading. Many questions give a few rows and a query and ask how many rows come back. Others describe a broken table design or two transactions running at once. You can work all of these out by hand if you follow the order in which SQL actually evaluates.

## The order SQL is evaluated in

`FROM and JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY`

This explains two things students often memorise without understanding: `WHERE` cannot use `SUM()` because no groups exist yet, and `HAVING` can.

**Worked example.** Table `orders`:

| city | amount |
|---|---|
| Lahore | 500 |
| Lahore | 700 |
| Quetta | 900 |
| Karachi | 300 |

```sql
SELECT city, SUM(amount)
FROM orders
WHERE amount > 400
GROUP BY city
HAVING SUM(amount) > 800;
```

`WHERE` removes the Karachi row. The groups are Lahore (1200) and Quetta (900). Both pass `HAVING`, so the answer is two rows.

## Counting rows in joins

- **Inner join:** only matching pairs.
- **Left join:** all matching pairs, plus one row for each left row with no match, padded with `NULL`.
- **Cross join:** rows of A × rows of B.

Ten customers, three without orders and seven with two orders each, give 14 rows from an inner join and 17 from a left join. The common wrong answer is 10, which assumes a left join returns exactly one row per customer.

## NULL is not a value

`NULL` means unknown, so `phone = NULL` is never true. Use `phone IS NULL`. `COUNT(*)` counts rows; `COUNT(phone)` counts only rows where `phone` is not `NULL`.

## Normalisation as a set of questions

Consider `Enrolment(StudentID, CourseID, StudentName, Grade)` with the key `{StudentID, CourseID}`.

1. **1NF:** is every cell a single value? Yes.
2. **2NF:** does every non-key column depend on the *whole* key? No. `StudentName` depends on `StudentID` alone. This is a partial dependency.
3. **3NF:** does any non-key column depend on another non-key column? Check this after fixing step 2.

The fix is to move `StudentName` to `Student(StudentID, StudentName)`. The benefit is practical: a corrected spelling is changed in one row, not in every enrolment.

## Finding a candidate key

Given `R(A, B, C, D)` with `A → B`, `B → C` and `D` not on any right side, start with the attributes that no dependency can produce. `A` and `D` never appear on the right, so both must be in every key. The closure of `AD` is `{A, D, B, C}`, which is everything. So `AD` is the only candidate key.

## Transactions running together

Two clerks each read "1 seat left" and both sell it. Each transaction is correct alone; together they produce a **lost update**. Possible cures are to lock the row when reading it (`SELECT ... FOR UPDATE`), to use a stricter isolation level, or to make the change conditional: `UPDATE ... SET seats = seats - 1 WHERE id = 7 AND seats > 0`, then check how many rows changed.

Match the symptom to the property: half-finished transfers are an **atomicity** failure, interference is **isolation**, and committed data lost after a crash is **durability**.

## Indexes: when they help and when they do not

An index speeds up finding rows but must be updated on each write. It also cannot normally help if the query hides the column inside a function:

```sql
WHERE YEAR(created_at) = 2026                 -- a plain index is not used
WHERE created_at >= '2026-01-01'
  AND created_at <  '2027-01-01'              -- a range scan can use it
```

## Relational or NoSQL

Base the choice on the data. Fees and payments need constraints and multi-row transactions, so a relational database fits. A catalogue in which each product type has different attributes may suit a document store. "NoSQL is faster" is not a reason by itself, and an option worded like that is usually a distractor.

## Mistakes that cost marks

- Using `HAVING` to filter ordinary rows, or `WHERE` to filter groups.
- Forgetting that `DELETE` without a `WHERE` clause removes every row.
- Declaring a table to be in 2NF without checking whether the key is composite.
- Adding an index to every column. Writes slow down and most of the indexes are never used.

## How to revise it

Create two tables of about six rows in SQLite, which is free and needs no server. Predict the row count of ten joins and groupings before you run them. Then take one messy spreadsheet from real life and normalise it to 3NF, writing down each dependency you used.
