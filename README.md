# European Airbnb Property Pattern Analysis

An exploratory data analysis (EDA) of Airbnb listings across 10 major European cities. It compares weekday and weekend prices, room-type mix, and how listings relate to distance from the city centre and to local attraction and restaurant density.

[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![License: none specified](https://img.shields.io/badge/license-none%20specified-lightgrey.svg)](#license)

---

## Table of contents

- [What it analyses](#what-it-analyses)
- [Key questions](#key-questions)
- [Cities covered](#cities-covered)
- [Data](#data)
- [Quick start](#quick-start)
- [How the script works](#how-the-script-works)
- [Outputs](#outputs)
- [Project layout](#project-layout)
- [Notes and limitations](#notes-and-limitations)
- [License](#license)

---

## What it analyses

The script loads a weekday and a weekend listings file for each city, tags each row with its city and whether it was a weekday, and combines all 20 files into one dataset. It then produces these views:

| # | Analysis | What it shows |
|---|---|---|
| 1 | **Listing counts by city and day type** | How many listings each city has on weekdays vs. weekends |
| 2 | **Total price by city and day type** | Price spread (box plot, outliers hidden) for weekdays vs. weekends |
| 3 | **Room type mix by city** | Share of entire homes, private rooms and shared rooms, as a stacked bar chart |
| 4 | **Price by city and room type** | Price spread for each room type, per city |
| 5 | **Listing density by distance** | Kernel density of distance from the city centre, per city |
| 6 | **Price vs. attraction index** | Regression lines of total price against the attraction index, per city |
| 7 | **Price vs. restaurant index** | Regression lines of total price against the restaurant index, per city |
| 8 | **Price vs. distance from centre** | Regression lines of total price against distance, per city |

## Key questions

- Do listings in some cities cost more on weekends than on weekdays, or the other way around?
- How does the mix of entire homes, private rooms and shared rooms differ between cities?
- Does price fall as listings move away from the city centre?
- Are listings near more attractions or restaurants more expensive, and does that differ by city?

## Cities covered

Paris, Rome, Vienna, Amsterdam, Athens, Barcelona, Berlin, Budapest, Lisbon and London.

## Data

The script reads 20 CSV files from a `data/` folder, two per city:

```
data/
  paris_weekdays.csv     paris_weekends.csv
  rome_weekdays.csv      rome_weekends.csv
  vienna_weekdays.csv    vienna_weekends.csv
  amsterdam_weekdays.csv amsterdam_weekends.csv
  athens_weekdays.csv    athens_weekends.csv
  barcelona_weekdays.csv barcelona_weekends.csv
  berlin_weekdays.csv    berlin_weekends.csv
  budapest_weekdays.csv  budapest_weekends.csv
  lisbon_weekdays.csv    lisbon_weekends.csv
  london_weekdays.csv    london_weekends.csv
```

**The data files are not included in this repository.** The `.gitignore` excludes all `*.csv` files, so you need to place your own copies in `data/` before running the script.

The script expects these columns:

| Column | Used for |
|---|---|
| `realSum` | Total price for the listing (2 people, 2 days) |
| `room_type` | Room type (entire home, private room, shared room) |
| `dist` | Distance from the city centre |
| `attr_index` | Attraction index |
| `rest_index` | Restaurant index |
| `Unnamed: 0` | A leftover index column. It is dropped on load |

The script adds two columns itself: `city` and `weekday` (`True` for weekday files, `False` for weekend files).

## Quick start

Requires Python 3.11 or later, because the pinned pandas 3.0 and numpy 2.4 versions need it.

```bash
git clone https://github.com/<you>/Europe-Airbnb-Property-Pattern-Analysis.git
cd Europe-Airbnb-Property-Pattern-Analysis

python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

pip install -r requirements.txt

mkdir -p data                     # then copy the 20 CSV files into data/
python europe_airbnb_property_insights.py
```

The script prints a dataset summary and a missing-value check to the console. It then opens each chart in a window in turn. Close each window to show the next one.

### Pinned versions

`requirements.txt` pins the versions the analysis was run with:

| Package | Version |
|---|---|
| pandas | 3.0.2 |
| numpy | 2.4.4 |
| seaborn | 0.13.2 |
| matplotlib | 3.10.8 |
| contourpy | 1.3.3 |
| cycler | 0.12.1 |
| fonttools | 4.62.1 |
| kiwisolver | 1.5.0 |
| packaging | 26.1 |
| pillow | 12.2.0 |
| pyparsing | 3.3.2 |
| python-dateutil | 2.9.0.post0 |
| six | 1.17.0 |
| tzdata | 2026.1 |

## How the script works

The script is a single top-to-bottom file, split into six sections:

1. **Data import and initialisation.** Reads the 20 CSV files and tags each with `city` and `weekday`.
2. **Data manipulation and cleaning.** Concatenates the files, drops the `Unnamed: 0` column and removes duplicate rows. Prints `info()` and a missing-value count.
3. **Weekdays vs. weekends.** Counts listings per city and day type, then plots listing counts and total price by day type.
4. **Room type distribution.** Computes each city's room-type shares and plots them as a stacked horizontal bar chart. Labels are shown only for segments above 5%.
5. **Pricing by city and room type.** Plots price spread for each room type in each city.
6. **Geospatial and attraction correlations.** Plots distance density (kernel density) and regression lines for price against distance, attraction index and restaurant index.

## Outputs

Everything is shown on screen with `matplotlib`. The script does not save image files. To keep a chart, use the save button in the plot window, or add `plt.savefig(...)` before each `plt.show()`.

## Project layout

```
.
├── europe_airbnb_property_insights.py   Main analysis script
├── requirements.txt                     Pinned Python dependencies
├── .gitignore                           Ignores data CSVs, IDE files, venvs and caches
└── data/                                Not included. Place the 20 CSV files here
```

## Notes and limitations

- **Data is not included.** The script will fail with `FileNotFoundError` until the CSV files are in `data/`.
- **Price units are not labelled in the data.** The chart axis describes `realSum` as the total price for 2 people over 2 days, in euros. Check the source dataset's documentation before quoting these figures.
- **Regression lines are not confidence-checked.** The price plots fit straight lines per city and show no scatter points or confidence bands, so they describe trends, not precise effects.
- **Box plots hide outliers.** Price box plots exclude outliers (`showfliers=False`), so extreme prices do not appear.
- **Charts are interactive.** Each `plt.show()` blocks until its window is closed, so the script will not run to the end until all charts are closed.
- **Script style.** The code runs at module level with no functions. Refactoring it into functions, or into a notebook, would make it easier to reuse and test.

## License

No license file is included in this repository. Until one is added, the code is under default copyright, which means others cannot reuse it without permission. Add a `LICENSE` file (for example MIT) if you want to allow reuse.