INSERT INTO foods (name, heavy_on, cooking_time, diet, effort, meal_prep) VALUES ('Cheese Toast', 'Carbs', 10, 'vegetarian', 1, 0 );

INSERT INTO ingredients (ingredient_name) VALUES ('cheese');
INSERT INTO ingredients (ingredient_name) VALUES ('bread');

INSERT INTO food_ingredients (food_id, ing_id) VALUES (1, 1);
INSERT INTO food_ingredients (food_id, ing_id) VALUES (1, 2);
