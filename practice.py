#list

# numbers = [20, 60, 70]
# numbers.append(90)
# numbers.remove(60)
# print(numbers)

# Set

# my_set = {20,40,60,30,70}
# print(my_set)

# my_dict = {
#     "name": "Anurag",
#     "age": "32"
# }
# name = my_dict["name"]
# age = my_dict["age"]
# print("My name is " + name + " and my age is " + age)
# print(my_dict)

# Remove duplicates from list
my_list = [1, 2, 3, 2, 4, 1, 5]
# my_list.reverse()
# print(my_list)
# sorted_list = sorted(set(my_list))
# max = sorted_list[-1]
# min = sorted_list[0]
# print("Max:", max)
# print("Min:", min)

# Count frequency of elements in list
# freq = {}

# for num in my_list:
#     if num in freq:
#         freq[num] += 1
#     else:
#         freq[num] = 1

# print(freq)

# Merge two dictionaries
# dist1 = {'a': 1, 'b': 2}
# dist2 = {'c': 3, 'd': 4}
# merged_dict = {**dist1, **dist2}
# print(merged_dict)

# Find common elements in two sets
# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# common_elements = (set1 & set2)
# print(common_elements)

# Generate squares of numbers from 1 to 10.
# sqrs = {n: n * n for n in range(1,11)}
# print(sqrs)

# Find even numbers in a list using set comprehension
# even_num = { n for n in my_list if n % 2 == 0}
# print(even_num)

# Uppercase names in a list using set comprehension
# name_list = ["Anurag", "Rohit", "Saurabh", "Aman"]
# cap_list = { n.upper() for n in name_list }
# print(cap_list)

# Create a dictionary mapping numbers to their cubes.
# cube_dict = { n: n ** 3 for n in range(1, 11) }
# print(cube_dict)

# def is_palindrome(text: str) -> bool:
#     if len(text) <= 1:
#         return True
#     elif text[0] != text[-1]:
#         return False
#     return bool(is_palindrome(text[1:-1]))

# print(is_palindrome("racecar"))

# def count_frequency(numbers: list[int]) -> dict[int, int]:
#     freq = {}
#     for n in numbers:
#         if n in freq:
#             freq[n] += 1
#         else:
#             freq[n] = 1
#     return freq

# print(count_frequency(my_list))