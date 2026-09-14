from collections import namedtuple
# for exer 5

# 1. Swap without a temp variable
# Write a function swap(a, b) that returns a and b swapped, using tuple unpacking (not a temporary variable). Then try it on x, y = swap(x, y).

print("Exer 1:")
def swap(a,b):
    a, b = b, a
    return a, b

print(swap(5, 9))

x, y = swap(8, 7)
print(x)
print(y)
print("\n\n")


# 2. Multiple return values
# Write divide_and_remainder(a, b) that returns both the quotient and remainder as a tuple. Call it and unpack both values in one line.

print("Exer 2:")
def divide_and_remainder(a, b):
    quotient = a // b
    remainder = a % b
    return quotient, remainder
# calling AND unpacking variables in one line (cooooool)
quotient, remainder = divide_and_remainder(4,2)
print(quotient)
print(remainder)
print("\n\n")


# 3. Coordinates as dict keys
# You're building a simple grid-based game. Store which cells are "occupied" using a dict where keys are (row, col) tuples. 
# Write a function is_occupied(grid, row, col) that checks membership. 

print("Exer 3:")
grid = {
    (1, 0): True,
    (1, 4): True,
    (2, 3): False,
    (0, 2): True,
    (2, 5): False
}

def is_occupied(grid, row, col):

    if (row, col) in grid:
        # print("Cell in grid")
        # if grid[(row, col)] == True: (redundant, if clause alread checks whether its true or false)
        if grid[(row, col)]:
            print("Cell is occupied")
            return True
        else:
            print("Cell is NOT occupied")
            return False
    else:
        print("Cell not in grid")
        return None

print(is_occupied(grid, 1, 0))
print(is_occupied(grid, 2, 2))
print(is_occupied(grid, 2, 5))
print("\n\n")

# QUESTION: Why not use a list of [row, col] pairs instead?
# ANSWER: Storing occupied cells in a dict performs better than having them as list elements. 
# When looking up/searching for occupied cells, a dict's O(1) search beats a list's O(n) search


# 4. Unpacking with *
# Given a tuple of exam scores (88, 92, 79, 95, 60, 85), write one line using star-unpacking to grab 
# the first score, the last score, and "everything in between" as separate variables.

print("Exer 4:")
exam_scores = (88, 92, 79, 95, 60, 85)
first, *middle, last = exam_scores
print(first)
print(middle)
# print(type(middle))
print(last)
print("\n\n")


# 5. Returning named data
# Use collections.namedtuple to create a Book type with title, author, and year. Create three books, 
# put them in a list, and sort the list by year using sorted() with a key

print("Exer 5:")
Book = namedtuple("Book", ["title", "author", "year"])
B1 = Book("Hello", "Luan", 2005)
B2 = Book("World", "Ta", 2003)
B3 = Book("Rawr", "XD", 1990)
books = [B1, B2, B3]
# print(books)
print(sorted(books, key=lambda book: book.year))
print("\n\n")


# 6. Tuple as a cache key
# Write a function expensive_computation(a, b, c) (just have it sleep or print "computing…"). 
# Then write a manual memoization wrapper using a dict where the key is (a, b, c). 
# Call the function twice with the same arguments and prove the second call skips the "computing" step.

print("Exer 6:")
cache = {}

def expensive_computation(a, b, c):
    print("Computing...")
    return "Results"

def memoization_wrapper(a, b, c):
    key = a, b, c
    if key in cache:
        # return the result in the cache, saves computational powers
        print("Key in cache, returning cache result..")
        return cache[key]
    else:
        print("Key not in cache, running calculations...")
        results = expensive_computation(a, b, c)
        cache[key] = results
        return results

print(memoization_wrapper(1, 2, 3))
# print(cache)
print(memoization_wrapper(1, 2, 3))
# print(cache)
print("\n\n")


# 7. Immutability check. Predict the output before running, then verify:

# print("Exer 7:")
# t = (1, 2, [3, 4])
# t[2] += [5]
# print(t)
# print("\n\n")

# prediction, output: 1, 2, [3, 4, [5]]
# answer: wrong output. TypeError because t is a tuple. I focused more on the list elements and didn't realize this was a tuple.


# 8. Zipping into tuples
# Given names = ["Ana", "Ben", "Cid"] and scores = [88, 91, 76], use zip() to 
# build a list of (name, score) tuples, then print each as "Ana scored 88" by 
# unpacking in a for loop.

print("Exer 8:")
names = ["Ana", "Ben", "Cid"]
scores = [88, 91, 76]

for name, score in zip(names, scores):
    print(f"{name} scored {score}")
print("\n\n")


# 9. Tuple comparison
# Without writing a custom comparator, sort this list of (last_name, first_name) tuples alphabetically by last name, 
# then first name: [("Smith", "Anna"), ("Adams", "Zoe"), ("Smith", "Aaron")]. 
# Why does this "just work" with plain sorted()?

print("Exer 9: ")
names = [("Smith", "Anna"), ("Adams", "Zoe"), ("Smith", "Aaron")]
# INCORRECT: this approach sorts by last name, and in the next line by first name. What the problem is asking for is
# to sort them by both at the same time. Smith == Smith, but Anna should come after Aaron
print("Sorting by last name: ")
print(sorted(names, key=lambda name: name[0]))
print("Sorting by first name: ")
print(sorted(names, key=lambda name: name[1]))

# CORRECT: *used AI to help*
print("\nCorrect approach, sorting both last then first name: ")
print(sorted(names))
print("\n\n")


# 10. Fixed-size record validation
# Write a function parse_rgb(tup) that takes a tuple, and raises a ValueError if it doesn't have 
# exactly 3 elements, or if any element isn't between 0–255. 
# Use it to validate (255, 0, 128) vs (255, 0).

print("Exer 10:")
def parse_rgb(tup):
    if len(tup) != 3:
        raise ValueError(f"You need exactly 3 values for this to work. (Expected 3, got {len(tup)})")
    for value in tup:
        if not (0 <= value <= 255):
            raise ValueError(f"{value} out of range. Must be from 0 to 255")
    return True

testList = [(255, 0), (255, 0, 4, 7), (256, 9, 2), (255, -1, 4), (0, 3, 6)]

for test in testList:
    try:
        parse_rgb(test)
        print(f"{test}: valid")
    except ValueError as e:
        print(f"{test}: {e}")

print("\n\n")