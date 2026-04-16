import csv
import os

# Expected number of columns in the CSV (not strictly enforced, but useful context)
COLUMN_AMOUNT = 8

# Raw CSV data storage
csv_file = []

# Output tables
institutions_table = []
teams_table = []

# Maps normalized institution name -> ID
institution_id_map = {}


def safe_get(row, idx):
    """
    Safely retrieve a value from a row by index.

    Args:
        row (list): A list representing a CSV row.
        idx (int): Index of the desired column.

    Returns:
        str: The stripped value at the given index, or an empty string
             if the index is out of bounds or the value is None.
    """
    return row[idx].strip() if idx < len(row) and row[idx] is not None else ""


def read_csv_file(filename):
    """
    Reads a CSV file and stores its contents in the global csv_file list.

    Args:
        filename (str): Path to the CSV file.

    Side Effects:
        - Populates the global `csv_file` list with rows from the file.
        - Prints an error message if the file does not exist.
    """
    global csv_file

    if not os.path.exists(filename):
        print("Unable to open file")
        return

    with open(filename, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            # Strip whitespace from each cell
            csv_file.append([cell.strip() for cell in row])


def create_institutions_table():
    """
    Builds the institutions table from the raw CSV data.

    Each unique institution is assigned a unique ID. Duplicate institutions
    (based on case-insensitive name comparison) are ignored.

    Side Effects:
        - Populates the global `institutions_table`.
        - Populates the global `institution_id_map`.
    """
    global institutions_table, institution_id_map

    # Add header row
    institutions_table.append(["ID", "Name", "City", "State/Province", "Country"])

    institution_id = 0

    # Skip header row (start at index 1)
    for i in range(1, len(csv_file)):
        row = csv_file[i]

        name = safe_get(row, 0)
        city = safe_get(row, 2)
        state = safe_get(row, 3)
        country = safe_get(row, 4)

        # Normalize name for deduplication
        key = name.lower()

        # Skip duplicate institutions
        if key in institution_id_map:
            continue

        # Assign new ID
        institution_id += 1
        institution_id_map[key] = str(institution_id)

        # Add row to institutions table
        institutions_table.append([
            str(institution_id),
            name,
            city,
            state,
            country
        ])


def create_institutions_csv():
    """
    Writes the institutions table to 'Institutions.csv'.

    Prevents overwriting an existing file.

    Side Effects:
        - Creates 'Institutions.csv' if it does not already exist.
        - Prints status messages.
    """
    filename = "Institutions.csv"

    if os.path.exists(filename):
        print("Institutions.csv file already exists")
        return

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(institutions_table)

    print("Institutions.csv file created successfully")


def find_institution_id(institution_name):
    """
    Retrieves the ID of an institution by name.

    Args:
        institution_name (str): Name of the institution.

    Returns:
        str: The corresponding institution ID, or an empty string if not found.
    """
    return institution_id_map.get(institution_name.lower(), "")


def create_teams_table():
    """
    Builds the teams table from the raw CSV data.

    Each team is linked to its institution via the institution ID.

    Side Effects:
        - Populates the global `teams_table`.
    """
    # Add header row
    teams_table.append(["Team Number", "Advisor", "Problem", "Ranking", "Institution ID"])

    # Skip header row (start at index 1)
    for i in range(1, len(csv_file)):
        row = csv_file[i]

        team_number = safe_get(row, 1)
        advisor = safe_get(row, 5)
        problem = safe_get(row, 6)
        ranking = safe_get(row, 7)
        institution_name = safe_get(row, 0)

        # Look up institution ID
        institution_id = find_institution_id(institution_name)

        # Add row to teams table
        team_row = [team_number, advisor, problem, ranking, institution_id]
        teams_table.append(team_row)


def create_teams_csv():
    """
    Writes the teams table to 'Teams.csv'.

    Prevents overwriting an existing file.

    Side Effects:
        - Creates 'Teams.csv' if it does not already exist.
        - Prints status messages.
    """
    filename = "Teams.csv"

    if os.path.exists(filename):
        print("Teams.csv file already exists")
        return

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(teams_table)

    print("Teams.csv file created successfully")


def main():
    """
    Main execution function.

    Workflow:
        1. Read raw CSV data from '2015.csv'
        2. Create institutions table (deduplicated)
        3. Create teams table (linked to institutions)
        4. Export both tables to CSV files
    """
    read_csv_file("2015.csv")
    create_institutions_table()
    create_teams_table()
    create_institutions_csv()
    create_teams_csv()


# Entry point check
if __name__ == "__main__":
    main()