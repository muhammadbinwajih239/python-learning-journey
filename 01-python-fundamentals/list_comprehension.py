# LIST COMPREHENSION

numbers = [1, 2, 3, 4, 5, 6]


# 1. Basic List Comprehension

new_numbers = [number for number in numbers]

print(new_numbers)


# 2. List Comprehension with an Expression

squares = [number ** 2 for number in numbers]

print(squares)


# 3. List Comprehension with if (Filtering)

even_numbers = [number for number in numbers if number % 2 == 0]

print(even_numbers)


# 4. List Comprehension with Multiple Conditions

selected_numbers = [
    number for number in numbers
    if number > 2 and number < 6
]

print(selected_numbers)


# 5. List Comprehension with if-else

number_types = [
    "Even" if number % 2 == 0 else "Odd"
    for number in numbers
]

print(number_types)


# 6. List Comprehension with if-elif-else Logic

values = [-2, 0, 3]

number_status = [
    "Positive" if number > 0
    else "Negative" if number < 0
    else "Zero"
    for number in values
]

print(number_status)


# 7. Nested for Loops in List Comprehension

pairs = [
    (number, letter)
    for number in [1, 2]
    for letter in ["A", "B"]
]

print(pairs)


# 8. Nested List Comprehension (Flattening a List)

matrix = [[1, 2], [3, 4]]

flattened_list = [
    number
    for row in matrix
    for number in row
]

print(flattened_list)


# 9. String List Comprehension

words = ["python", "list", "comprehension"]

uppercase_words = [word.upper() for word in words]

print(uppercase_words)
