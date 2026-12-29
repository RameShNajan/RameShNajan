# Hi, I'm Ramesh Najan

I'm a data analyst interested in how sales, pricing and customer behaviour shape business decisions.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/dashboard.png">
  <img width="100%" src="./assets/dashboard.gif" alt="Sample monthly revenue in 2025 increased from $40,050 in January to $94,500 in December, with dips in March, June and September.">
</picture>

[Static dashboard](./assets/dashboard.png) · [SQL analysis](./analysis.sql) · [Sample data](./monthly.csv)

## Why did revenue rise when orders fell?

In this retail example, December had **80 fewer orders** than November, yet revenue grew by **$2,860**. I split revenue into order count and average order value to see what changed.

| Metric | November | December | Change |
|:---|---:|---:|---:|
| Orders | 1,580 | 1,500 | −5.1% |
| Average order value | $58 | $63 | +8.6% |
| Revenue | $91,640 | $94,500 | +3.1% |

At November’s average order value, losing 80 orders would have cost $4,640. The extra $5 per order across December’s 1,500 orders added $7,500, more than covering the loss.

**What I'd check next** — Did customers buy more items per order, or did they buy more expensive products? Answering that requires item quantities and prices. The monthly totals alone can't tell us.

<details>
<summary>Reproduce the analysis with Python and SQLite</summary>

The dataset contains 12 months of synthetic retail sales. From the repository root, run `python check.py` with Python 3.10 or later. It loads the CSV into an in-memory SQLite database, runs the SQL query and checks the December figures.

The query uses `LAG()` to compare consecutive months. January has no prior month in the dataset, so its percentage changes are empty.

[Python checks](./check.py) · [Dashboard source](./render.py)

</details>

<!-- Add verified project links and contact details here. Example:
## Selected projects

- [Project title](https://github.com/USERNAME/REPOSITORY) — State the question, method and one result.

[LinkedIn](https://www.linkedin.com/in/USERNAME/) · [Email](mailto:NAME@example.com)
-->
