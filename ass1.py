# Assignment 1: Demonstrate operations with various Python data types

# 1️⃣ Integer and Float
integer_var = 42
float_var = 3.14

# Arithmetic operations
sum_result = integer_var + float_var
difference = integer_var - float_var
product = integer_var * float_var
division = integer_var / float_var

print("=== Integer and Float Operations ===")
print(f"Sum: {sum_result}")
print(f"Difference: {difference}")
print(f"Product: {product}")
print(f"Division: {division}\n")

# 2️⃣ String
string_var = "Python"
string_concatenated = string_var + " Programming"
string_repeated = string_var * 3

print("=== String Operations ===")
print(f"Concatenation: {string_concatenated}")
print(f"Repetition: {string_repeated}\n")

# 3️⃣ List
list_var = [1, 2, 3, 4, 5]
list_var.append(6)          # Add element
third_item = list_var[2]    # Indexing
list_var[0] = 10            # Modify element

print("=== List Operations ===")
print(f"Updated List: {list_var}")
print(f"Third Element: {third_item}\n")

# 4️⃣ Tuple
tuple_var = (6, 7, 8, 9, 10)
new_tuple = (11, 12, 13)
a, b, c = new_tuple  # Unpacking

print("=== Tuple Operations ===")
print(f"Tuple: {tuple_var}")
print(f"Unpacked Values: a={a}, b={b}, c={c}\n")

# 5️⃣ Dictionary
dictionary_var = {'one': 1, 'two': 2, 'three': 3}
dictionary_var['four'] = 4
value_of_two = dictionary_var['two']
del dictionary_var['one']

print("=== Dictionary Operations ===")
print(f"Dictionary: {dictionary_var}")
print(f"Value of 'two': {value_of_two}\n")

# 6️⃣ Set
set_var = {1, 2, 3, 4, 5}
set_var.add(6)
set_var.remove(3)
union_set = set_var.union({7, 8})
intersection_set = set_var.intersection({2, 4, 6, 8})

print("=== Set Operations ===")
print(f"Updated Set: {set_var}")
print(f"Union: {union_set}")
print(f"Intersection: {intersection_set}\n")

# 7️⃣ Boolean
boolean_var = True
boolean_and = boolean_var and False
boolean_or = boolean_var or False
boolean_not = not boolean_var

print("=== Boolean Operations ===")
print(f"AND: {boolean_and}")
print(f"OR: {boolean_or}")
print(f"NOT: {boolean_not}\n")

print("✅ All data type operations demonstrated successfully!")
