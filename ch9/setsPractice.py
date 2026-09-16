# 1. Remove duplicates, but count them first
# Given a list of 1,000 random ints between 1–100, find how many unique values exist using a set, without writing a loop.
# print("Exer 1: ")
# import random
# scoped = [random.randint(1, 100) for _ in range(100)]
# result = set(scoped)
# print(result)
# print(len(result))
# print("\n\n")


# 2. Fast membership test
# Given a list of 100,000 "banned words" and a text of 10,000 words, write a function that returns all banned words found 
# in the text. Do it once with the banned words as a list, once as a set, and compare speed using time.time().

# come back to this after learning how to read/write text files


# 3. Find common interests
# Two users have lists of hobbies: user_a = ["reading", "hiking", "cooking"], user_b = ["gaming", "hiking", "cooking", "painting"]. 
# Find hobbies they share, hobbies only user_a has, and hobbies only user_b has — using set operations, not loops.

# print("Exer 2: ")
# user_a = ["reading", "hiking", "cooking"]
# user_b = ["gaming", "hiking", "cooking", "painting"]

# shared = set(user_a) & set(user_b)
# print(shared)
# only_a = set(user_a) - set(user_b)
# print(only_a)
# only_b = set(user_b) - set(user_a)
# print(only_b)
# print("\n\n")

# 4. Detect duplicates in one pass
# Write a function has_duplicates(lst) that returns True/False for whether a list has any repeated elements, using a set — no nested loops.

# print("Exer 4: ")
# def has_duplicates(lst):
#     if len(set(lst)) != len(lst):
#         print(set(lst))
#         return True
#     else:
#         print(set(lst))
#         return False

# import random
# samp = [random.randint(1, 5) for _ in range(10)]
# print(samp)
# print(has_duplicates(samp))
# ex = ["apple", "pear", "pineapple"]
# print(has_duplicates(ex))
# ex.append("apple")
# print(has_duplicates(ex))
# print("\n\n")

# 5. Unique characters
# Write a function is_isogram(word) that checks whether a word has no repeating letters (an "isogram"), like "lumber" (True) vs "error" (False), using set length comparison.

# same approach as exer 4


