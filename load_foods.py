import csv
import sqlite3

from pathlib import Path

Path("recipes.db").unlink(missing_ok=True)

connection=sqlite3.connect("recipes.db")
cursor=connection.cursor()

text=Path("schema.sql").read_text()
cursor.executescript(text)

def clean_ingr(raw_name):
    no_spaces = raw_name.strip()
    fixed =no_spaces.lower()
    return fixed
print(clean_ingr(" Tomato Sauce  "))

with open("data/food.csv", newline='', encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:

        cursor.execute(
            "INSERT INTO foods (name, heavy_on, cooking_time, diet, effort, meal_prep) VALUES (?,?,?,?,?,?)",
            (row["name"], row["heavy_on"], int(row["cooking_time"]), row["diet"] or None, int(row["effort"]), int(row["meal_prep"])),
            )

connection.commit()
connection.close()