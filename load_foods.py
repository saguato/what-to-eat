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

with open("data/food.csv", newline='', encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:

        cursor.execute(
            "INSERT INTO foods (name, heavy_on, cooking_time, diet, effort, meal_prep) VALUES (?,?,?,?,?,?)",
            (row["name"], row["heavy_on"], int(row["cooking_time"]), row["diet"] or None, int(row["effort"]), int(row["meal_prep"])),
        )   

        food_id=cursor.lastrowid

        ingredients = row["ingredients"]
        for ingredient in ingredients.split(";"):
            ing_name=clean_ingr(ingredient)

            cursor.execute(
                "INSERT OR IGNORE INTO ingredients (ingredient_name) VALUES (?)",
                (ing_name,)
            )

            cursor.execute(
                "SELECT ing_id FROM ingredients WHERE ingredient_name=?",
                (ing_name,)
            )
            ing_id=cursor.fetchone()[0]

            cursor.execute(
                "INSERT INTO food_ingredients (food_id, ing_id) VALUES (?, ?)",
                (food_id, ing_id)
            )

connection.commit()
connection.close()