import csv
import os

COLUMN_AMOUNT = 8

csv_file = []
institutions_table = []
teams_table = []

# Maps normalized institution name -> ID
institution_id_map = {}


def safe_get(row, idx):
    """Return row[idx] or empty string if missing."""
    return row[idx].strip() if idx < len(row) and row[idx] is not None else ""


def read_csv_file(filename):
    global csv_file

    if not os.path.exists(filename):
        print("Unable to open file")
        return

    with open(filename, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            csv_file.append([cell.strip() for cell in row])


def create_institutions_table():
    global institutions_table, institution_id_map

    institutions_table.append(["ID", "Name", "City", "State/Province", "Country"])

    institution_id = 0

    for i in range(1, len(csv_file)):
        row = csv_file[i]

        name = safe_get(row, 0)
        city = safe_get(row, 2)
        state = safe_get(row, 3)
        country = safe_get(row, 4)

        key = name.lower()

        if key in institution_id_map:
            continue

        institution_id += 1
        institution_id_map[key] = str(institution_id)

        institutions_table.append([
            str(institution_id),
            name,
            city,
            state,
            country
        ])


def create_institutions_csv():
    filename = "Institutions.csv"

    if os.path.exists(filename):
        print("Institutions.csv file already exists")
        return

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(institutions_table)

    print("Institutions.csv file created successfully")


def find_institution_id(institution_name):
    return institution_id_map.get(institution_name.lower(), "")


def create_teams_table():
    teams_table.append(["Team Number", "Advisor", "Problem", "Ranking", "Institution ID"])

    for i in range(1, len(csv_file)):
        row = csv_file[i]

        team_number = safe_get(row, 1)
        advisor = safe_get(row, 5)
        problem = safe_get(row, 6)
        ranking = safe_get(row, 7)
        institution_name = safe_get(row, 0)

        institution_id = find_institution_id(institution_name)

        team_row = [team_number, advisor, problem, ranking, institution_id]
        teams_table.append(team_row)


def create_teams_csv():
    filename = "Teams.csv"

    if os.path.exists(filename):
        print("Teams.csv file already exists")
        return

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(teams_table)

    print("Teams.csv file created successfully")


def main():
    read_csv_file("2015.csv")
    create_institutions_table()
    create_teams_table()
    create_institutions_csv()
    create_teams_csv()


if __name__ == "__main__":
    main()