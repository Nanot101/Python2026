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


# 6. Symmetric difference for a diffing tool
# You have old_tags = {"python", "backend", "api"} and new_tags = {"python", "frontend", "api"}. 
# Using one set operation, find which tags changed (added or removed) — not which stayed the same.

# print("Exer 6:")
# old_tags = {"python", "backend", "api"}
# new_tags = {"python", "frontend", "api"}
# print(new_tags.symmetric_difference(old_tags))
# print("\n\n")


# 7. Set as a "seen" tracker
# Write a function first_repeated_char(s) that returns the first character in a string that appears more than once, 
# scanning left to right, using a set to track what you've "seen so far." Test it on "swiss" → should return "s".

# print("Exer 7:")
# def first_repeated_char(s):
#     set_char = set()
#     for char in s:
#         if char not in set_char:
#             set_char.add(char)
#         else:
#             return char
        
# print(first_repeated_char("repeat"))
# print("\n\n")


# 8. De-duplicate while preserving order
# Given ["b", "a", "b", "c", "a", "d"], write code that removes duplicates but keeps the original order — 
# a set alone won't do this. (Hint: think about what dict.fromkeys() guarantees, or track a "seen" set alongside a list.)

# print("Exer 8:")
# ex = ["b", "a", "b", "c", "a", "d"]
# track = set()
# ordered_list = []
# for x in ex:
#     if x not in track:
#         track.add(x)
#         ordered_list.append(x)
# print(ordered_list)
# print("\n\n")


# 9. Subset checking for permissions
# A user has user_perms = {"read", "write"}. An action requires required_perms = {"read", "write", "delete"}. 
# Write a function can_perform(user_perms, required_perms) that returns whether the user has all the necessary permissions, using one set method — no loops.

# print("Exer 9:")
# user_perms = {"read", "write"}
# required_perms = {"read", "write", "delete"}

# def can_perform(user_perms, required_perms):
#     # if required_perms.issubset(user_perms):
#     #     return True
#     # else:
#     #     return False
#     return required_perms.issubset(user_perms)

# print(can_perform(user_perms, required_perms))
# print("\n\n")


# 10. Frozenset as a dict key
# You're caching results of a function that takes a set of tags as input (order shouldn't matter, e.g., {"a","b"} and {"b","a"} should hit the same cache entry).
# Write a memoizing wrapper that converts the input set to a frozenset before using it as a dict key. Prove that func({"a","b"}) and func({"b","a"}) return the 
# cached result on the second call.

cache = {} # empty dict

def some_func(cache_set):
    cache[cache_set] = 0.1

