CREATE TABLE foods (
    food_id INTEGER PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,
    heavy_on TEXT CHECK (heavy_on IN ('carbs', 'protein', 'veggies')),
    cooking_time INTEGER,
    diet TEXT CHECK (diet IN ('vegetarian', 'vegan')),
    effort INTEGER CHECK (effort BETWEEN 1 AND 5),
    meal_prep INTEGER CHECK (meal_prep IN (0, 1))
);

CREATE TABLE ingredients (
    ing_id INTEGER PRIMARY KEY,
    ingredient_name TEXT UNIQUE NOT NULL
);    

CREATE TABLE food_ingredients(
    food_id INTEGER NOT NULL,
    ing_id INTEGER NOT NULL,
    PRIMARY KEY (food_id, ing_id),
    FOREIGN KEY (food_id) REFERENCES foods (food_id),
    FOREIGN KEY (ing_id) REFERENCES ingredients (ing_id)
);