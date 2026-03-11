def lookup(dictionary, search_term):
    # Normalize search term for case-insensitive comparison
    search_term_lower = search_term.lower()

    # Find all matching keys
    matches = [key for key in dictionary.keys() if search_term_lower in key.lower()]

    # Handle cases based on number of matches
    if len(matches) == 0:
        raise KeyError("search term not found")
    elif len(matches) > 1:
        raise KeyError("multiple keys found")
    else:
        key = matches[0]
        return key, dictionary[key]


# ---------- Example Usage ----------
fruit = {"apple": 1, "banana": 2}

print(lookup(fruit, "Apple"))  # ('apple', 1)
print(lookup(fruit, "NANA"))  # ('banana', 2)

# Raises KeyError: search term not found
# print(lookup(fruit, "berry"))

# Raises KeyError: multiple keys found
# fruit = {"apple": 1, "pineapple": 3}
# print(lookup(fruit, "apple"))
