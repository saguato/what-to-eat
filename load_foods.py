import csv
import sqlite3

connection=sqlite3.connect("test.db")
cursor=connection.cursor()

with open("data/food.csv", newline='', encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:

        cursor.execute(
            "INSERT INTO foods (name, heavy_on, cooking_time, diet, effort, meal_prep) VALUES (?,?,?,?,?,?)",
            (row["name"], row["heavy_on"], int(row["cooking_time"]), row["diet"] or None, int(row["effort"]), int(row["meal_prep"])),
            )

connection.commit()
connection.close()