# Task 1: Flight Price Data Cleaning and Analysis

## Task
Clean a small flight dataset (route, airline, date, price) and make at least 4 charts showing price patterns. This project has 6.

## Data source
**The data is synthetic (made up).** It was created with `generate_dataset.py`. The airline names are invented, the prices are not real, and there is no customer data. Errors were added on purpose so they could be cleaned.

| Column | Meaning |
|---|---|
| `route` | Departure and arrival city |
| `airline` | Airline name (invented) |
| `date` | Date of the flight, in 2025 |
| `days_before_departure` | How many days before the flight it was booked |
| `price` | Ticket price in PKR |

## Method
1. Load the raw data and look for problems.
2. Remove duplicates, standardise names, and fix price and date formats.
3. Remove rows with missing values and prices above 3 times their route median.
4. Check the clean data.
5. Compare prices using a price index, where 100 is the normal price for that route.

## Results
615 raw rows became 568 clean rows.

| Question | Finding |
|---|---|
| Route | Lahore-Dubai has the highest median price (PKR 61,900), Lahore-Islamabad the lowest (PKR 15,100) |
| Airline | CityHop is the cheapest (index 83), SkyPak the most expensive (118) |
| Month | July (121), December (120) and June (114) are the most expensive |
| Weekday | Friday to Sunday is slightly higher (103 compared with 98) |
| Booking time | Booking 1-7 days before costs about 24% more than 31-60 days before |

**Limitation:** these patterns were built into the synthetic data, so they are not facts about real flights.

## How to run
1. Open `Task1_Flight_Price_Analysis.ipynb` in [Google Colab](https://colab.research.google.com) (File > Upload notebook).
2. Click **Runtime > Run all**.
3. When the upload button appears, choose `flights_raw.csv`.

No password or API key is needed.

## Files
| File | Purpose |
|---|---|
| `Task1_Flight_Price_Analysis.ipynb` | Notebook with code, charts and explanations |
| `flights_raw.csv` | Synthetic dataset before cleaning |
| `generate_dataset.py` | Script that created the dataset |
| `NOTES.md` | Pipeline and study notes |
