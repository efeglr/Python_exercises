# """
# =============================================================
#   DICTIONARY & SET EXERCISES
#   Work through these in order. Each builds on the last.
#   Try solving before looking anything up!
# =============================================================
# """

# ───────────────────────────────────────────────────────────
# PART 1: DICTIONARY FUNDAMENTALS
# ───────────────────────────────────────────────────────────

# Ex 1.1 — Create & Access
# Create a dict called `player` with keys: "name", "rank", "main_champ", "lp"
# Print each value individually using bracket notation.
# Then try accessing a key that doesn't exist — what happens?
player = {"name": None,"rank": None,"main_champ": None,"lp": None}
print(player["name"])
print(player["rank"])
print(player["main_champ"])
print(player["lp"])
# print(player["peak_rank"]) Gives me a KeyError

# Ex 1.2 — Safe Access
# Use .get() to access "win_rate" from `player` (it doesn't exist).
# Make it return "unknown" as a default instead of None.
player.get("winrate",print("unknown"))


# Ex 1.3 — Update & Delete
# Add "win_rate": 54.3 to `player`.
# Change "lp" to 1337.
# Remove "main_champ" using del, then try removing it again — handle the error.
player["winrate"] = 54.3
player.update({"lp":1337})
del player["main_champ"]
try: 
    del player["main_champ"]
except KeyError as err:
    print(f"Key {err} doesn't exist")

# Ex 1.4 — Looping
# Given this dict, print every key-value pair in the format "item: count"
inventory = {"health_potion": 5, "mana_potion": 3, "ward": 2, "elixir": 1}
# Then: print ONLY items where count >= 3.
for item in inventory:
    print(f"{item}: {inventory[item]}")

for item in inventory:
    if inventory[item] >= 3:
        print(f"{item}: {inventory[item]}")

# Ex 1.5 — Dictionary from Two Lists
# Combine these two lists into a single dict (hint: zip)
champions = ["Yasuo", "Ahri", "Thresh", "Jinx"]
win_rates = [49.1, 51.3, 50.8, 52.0]
combined_champ_wr = dict(zip(champions, win_rates))
for champ, winrate in combined_champ_wr.items():
    print(f"{champ} has a {winrate}% winrate")

# ───────────────────────────────────────────────────────────
# PART 2: SET FUNDAMENTALS
# ───────────────────────────────────────────────────────────

# Ex 2.1 — Create & Deduplicate
# Create a set from this list. How many unique elements are there?
tags = ["python", "flask", "python", "react", "flask", "docker", "python"]
tags_set = set(tags)
print(tags_set) #There are 4 unique elements {'react', 'flask', 'docker', 'python'}

# Ex 2.2 — Add & Remove
# Start with an empty set called `learned`.
# Add "html", "css", "javascript" one at a time.
# Remove "css" using .discard(). Then try .discard("rust") — what happens?
# Now try .remove("rust") — what happens? What's the difference?
learned = set()
learned.add("html")
learned.add("css")
learned.add("javascript")
learned.discard("css")
learned.discard("rust") # nothing happens here
#learned.remove("rust") this is giving me a keyerror. The difference is probably that i can safely remove items with discard, even if they are not part of the set

# Ex 2.3 — Membership Testing
# Given a set of banned_words, check if each word in a message is banned.
banned_words = {"cheat", "hack", "exploit", "boost"}
message = "I would never hack or exploit the game"
# Print every banned word found in the message.
for banned_word in banned_words:
    if banned_word in message:
        print(f"{banned_word} is in message")

# Ex 2.4 — Set Operations
# Find: union, intersection, difference, and symmetric_difference
frontend = {"html", "css", "javascript", "react", "typescript"}
backend = {"python", "flask", "javascript", "typescript", "docker"}
# What skills overlap? What's frontend-only? What's in one but not both?
union = frontend.union(backend)
print(f"Union: {union}")
intersection = frontend.intersection(backend)
print(f"Intersection: {intersection}")
difference = frontend.difference(backend)
print(f"Difference: {difference}")
symmetric_difference = frontend.symmetric_difference(backend)
print(f"Symmetric difference: {symmetric_difference}")
# ───────────────────────────────────────────────────────────
# PART 3: COMBINING DICTS & SETS
# ───────────────────────────────────────────────────────────

# Ex 3.1 — Counting with Dicts
# Count how many times each word appears in this list.
# Build the frequency dict manually (no Counter import).
words = ["the", "cat", "sat", "on", "the", "mat", "the", "cat"]
words_dict = {}
for word in words:
    if word not in words_dict:
        words_dict[word] = 1
    else:
        words_dict[word] += 1
print(words_dict.items())

# Ex 3.2 — Grouping with Dicts
# Group these students by their grade. Result should look like:
# {"A": ["Alice", "Charlie"], "B": ["Bob"], ...}
students = [
    ("Alice", "A"), ("Bob", "B"), ("Charlie", "A"),
    ("Diana", "C"), ("Eve", "B"), ("Frank", "A")
]
grouped_grades = {}
for name,grade in students:
    if grade in grouped_grades.keys():
        grouped_grades[grade].append(name)
    else:
        grouped_grades[grade] = [name]
print(grouped_grades.items())

# Ex 3.3 — Dict + Set: Unique Visitors
# Each key is a day, each value is a list of user IDs who visited.
# Find: (a) all unique visitors across all days
#        (b) users who visited EVERY day
#        (c) users who visited on Monday but not Friday
visits = {
    "Monday":    [1, 2, 3, 4, 5],
    "Tuesday":   [2, 3, 6, 7],
    "Wednesday": [1, 3, 5, 8],
    "Thursday":  [2, 3, 5, 6],
    "Friday":    [3, 5, 7, 9]
}


# Ex 3.4 — Inverting a Dict
# Flip this dict so values become keys and keys become values.
# Watch out: what if two keys share the same value?
role_map = {"Alice": "admin", "Bob": "user", "Charlie": "admin", "Diana": "mod"}
# Expected: {"admin": ["Alice", "Charlie"], "user": ["Bob"], "mod": ["Diana"]}
inverted = {}
for key, value in role_map.items():
    if value in inverted:
        inverted[value].append(key)
    else:
        inverted[value] = [key]
print(inverted.items())

# ───────────────────────────────────────────────────────────
# PART 4: REAL-WORLD MINI PROBLEMS
# ───────────────────────────────────────────────────────────

# Ex 4.1 — Two Sum (revisited, dict approach)
# Given a list of numbers and a target, return the INDICES of two numbers
# that add up to the target. Use a dict for O(n) lookup.
nums = [2, 7, 11, 15, 1, 8]
target = 9
dict_nums = {}
indices = []
for counter,num in enumerate(nums):
    x = target - num
    if x in dict_nums:
        indices.append((counter,dict_nums[x]))
    dict_nums[num] = counter
print(indices)

# Ex 4.2 — First Non-Repeating Character
# Find the first character in a string that doesn't repeat.
text = "aabbcddeffg"
# Expected: "c"
dict_42 = {}
for letter in text:
    if letter in dict_42.keys():
        dict_42[letter] += 1
    else:
        dict_42[letter] = 1
for letter, counter in dict_42.items():
    if counter == 1:
        print(letter)
        break


# Ex 4.3 — Symmetric Pairs
# Given a list of (a, b) pairs, find all pairs where (b, a) also exists.
# Use a set for efficient lookup.
pairs = [(1, 2), (3, 4), (2, 1), (5, 6), (4, 3), (7, 8)]
# Expected: [(1, 2), (3, 4)] (or similar — just one from each symmetric pair)
set_43 = set()
for pair in pairs:
    tmp = (pair[1],pair[0])
    if tmp in set_43:
        print(pair)
    set_43.add(pair)

# Ex 4.4 — Merge Permissions
# Two dicts represent user permissions from different systems.
# Merge them: if a user exists in both, combine their permission SETS.
system_a = {
    "alice": {"read", "write"},
    "bob": {"read"},
    "charlie": {"admin", "read"}
}
system_b = {
    "alice": {"execute"},
    "bob": {"write", "delete"},
    "diana": {"read"}
}
# Expected merged: alice has {read, write, execute}, bob has {read, write, delete}, etc.

merged_system = {}
for name in system_a:
    if name in system_b.keys():
        # merged_system[name] = [system_a.get(name),system_b.get(name)]
        merged_system[name] = system_a.get(name).union(system_b.get(name))
    else:
        merged_system[name] = system_a.get(name)

for name,user_permission in system_b.items():
    if name not in merged_system.keys():
         merged_system[name] = system_b.get(name)

print(merged_system.items())