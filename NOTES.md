# Task 1 Notes

## Pipeline

```mermaid
flowchart TD
    A[flights_raw.csv: 615 rows] --> B[Inspect problems]
    B --> C[Remove 15 duplicates: 600 rows]
    C --> D[Fix names, prices and dates]
    D --> E[Remove 26 rows with missing values: 574 rows]
    E --> F[Remove 6 price errors: 568 rows]
    F --> G[Check the clean data]
    G --> H[Make 6 charts]
    H --> I[Write results]
```

## What each step does

| Step | Main code | Why |
|---|---|---|
| Load | `pd.read_csv()` | Turns the CSV file into a table |
| Inspect | `isna().sum()`, `duplicated().sum()` | Shows what needs fixing |
| Duplicates | `drop_duplicates()` | Repeated rows would be counted twice |
| Names | `str.strip()`, `str.lower()`, `map()` | `SKYPAK` and `skypak` become one airline |
| Price | `str.replace()`, `pd.to_numeric()` | Text such as `PKR 22,000` cannot be averaged |
| Date | `pd.to_datetime(format=...)` | Needed to get the month and weekday |
| Missing | `dropna()` | Guessing values could change the results |
| Outliers | price above 3 x route median | Finds prices with an extra zero |
| Check | `assert` | Stops the notebook if something is wrong |
| Charts | `groupby().median()` | Finds the typical price for each group |

## Questions a team leader may ask

**Why use the median and not the average?**
A few very high prices can pull the average up. The median is the middle value, so it changes less.

**What is the price index?**
Price divided by the route's median price, times 100. It allows a fair comparison between cheap and expensive routes. 120 means 20% above normal.

**Why not use one price limit for every route?**
A normal Dubai price would look like an error next to domestic flights. Each route is compared with itself.

**Why remove missing prices instead of filling them in?**
Price is what we are studying, so invented values would affect the results. Only 26 of 600 rows were removed.

**Is this real data?**
No. It is synthetic and clearly labelled. The patterns were built in, so they do not describe real flights.
