# Challenge-5: CSV Data Parser

A Python utility that parses competition data from a raw CSV file and normalizes it into two relational tables — **Institutions** and **Teams** — exported as separate CSV files.

## Overview

This script reads a source CSV file (`2015.csv`) containing math/engineering competition results and splits the data into two clean, deduplicated output files. Institutions are assigned unique IDs, and each team is linked back to its institution via that ID — mirroring a simple relational database structure.

## Files

| File | Description |
|------|-------------|
| `DataParser.py` | Main Python script that parses and exports the data |
| `2015.csv` | Source data file containing raw competition results |
| `.gitignore` | Standard Python gitignore |

## Output

Running the script produces two new CSV files:

### `Institutions.csv`
| Column | Description |
|--------|-------------|
| ID | Auto-incremented unique institution identifier |
| Name | Institution name |
| City | City of the institution |
| State/Province | State or province |
| Country | Country |

### `Teams.csv`
| Column | Description |
|--------|-------------|
| Team Number | The team's assigned number |
| Advisor | Faculty/staff advisor name |
| Problem | Competition problem attempted |
| Ranking | Team's final ranking |
| Institution ID | Foreign key linking to `Institutions.csv` |

## Requirements

- Python 3.x
- No external dependencies — uses only the standard library (`csv`, `os`)

## Usage

1. Make sure `2015.csv` is in the same directory as `DataParser.py`.
2. Run the script:

```bash
python DataParser.py
```

3. `Institutions.csv` and `Teams.csv` will be created in the current directory.

> **Note:** The script will not overwrite existing output files. If `Institutions.csv` or `Teams.csv` already exist, the script will skip creating them and print a warning.

## How It Works

1. **Read** — Loads `2015.csv` into memory, stripping whitespace from all cells.
2. **Build Institutions Table** — Iterates over rows and assigns a unique ID to each institution, deduplicating by case-insensitive name comparison.
3. **Build Teams Table** — Iterates over rows again and links each team to its institution using the ID map built in step 2.
4. **Export** — Writes both tables to their respective CSV files, guarding against accidental overwrites.
