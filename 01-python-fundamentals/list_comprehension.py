# ==========================================
# LIST COMPREHENSION
# ==========================================
#
# List comprehension is a concise way to create a new list
# from an existing iterable, such as a list or range.
#
# Basic syntax:
# new_list = [expression for item in iterable]
#
# With a filtering condition:
# new_list = [expression for item in iterable if condition]


# ==========================================
# 1. Creating a List with List Comprehension
# ==========================================

numbers = [1, 2, 3, 4, 5]

# Create a new list containing numbers from 1 to 5.
new_numbers = [number for number in numbers]

print("New List:", new_numbers)


# ==========================================
# 2. Transforming List Elements
# ==========================================

# Create a list of squares.
squares = [number ** 2 for number in numbers]

print("Squares:", squares)

# Create a list of cubes.
cubes = [number ** 3 for number in numbers]

print("Cubes:", cubes)

# Double every number in the list.
doubled_numbers = [number * 2 for number in numbers]

print("Doubled Numbers:", doubled_numbers)


# ==========================================
# 3. Filtering Elements with if
# ==========================================

# The if condition at the end keeps only matching elements.
even_numbers = [number for number in numbers if number % 2 == 0]

print("Even Numbers:", even_numbers)

odd_numbers = [number for number in numbers if number % 2 != 0]

print("Odd Numbers:", odd_numbers)


# ==========================================
# 4. Using if-else in List Comprehension
# ==========================================

# if-else is placed before the for loop.
# It decides which value will be added to the new list.

number_labels = [
    "Even" if number % 2 == 0 else "Odd"
    for number in numbers
]

print("Number Labels:", number_labels)


# ==========================================
# 5. String List Comprehension
# ==========================================

fruits = ["apple", "banana", "mango", "orange"]

# Convert every fruit name to uppercase.
uppercase_fruits = [fruit.upper() for fruit in fruits]

print("Uppercase Fruits:", uppercase_fruits)

# Keep only fruit names that contain more than five characters.
long_fruit_names = [fruit for fruit in fruits if len(fruit) > 5]

print("Long Fruit Names:", long_fruit_names)


# ==========================================
# 6. Traditional for Loop vs List Comprehension
# ==========================================

# Using a traditional for loop:
loop_squares = []

for number in numbers:
    loop_squares.append(number ** 2)

print("Squares (For Loop):", loop_squares)

# Using list comprehension:
comprehension_squares = [number ** 2 for number in numbers]

print("Squares (List Comprehension):", comprehension_squares)


# ==========================================
# 7. Practice Exercises
# ==========================================

# Try to solve these exercises yourself.
# Write your solutions below each question.

practice_numbers = [3, 6, 9, 12, 15, 18, 21, 24]
practice_words = ["python", "data", "science", "code", "learning"]

# Exercise 1:
# Create a new list containing the square of each number
# in practice_numbers.


# Exercise 2:
# Create a new list containing only numbers greater than 10
# from practice_numbers.


# Exercise 3:
# Create a new list containing the first letter of each word
# in practice_words.


# Exercise 4:
# Convert every word in practice_words to uppercase.


# Exercise 5:
# Create a list that labels each number in practice_numbers
# as "Even" or "Odd" using if-else.


# ==========================================
# IMPORTANT NOTES
# ==========================================

# 1. List comprehension creates a new list.
# 2. The expression determines what value is added.
# 3. The for loop goes through each item in the iterable.
# 4. An if condition at the end filters elements.
# 5. An if-else expression before the for loop chooses a value.
# 6. Use list comprehension for simple and readable operations.
# 7. A regular for loop can be clearer for complex logic.
