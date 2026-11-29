
# Data Wrangler - Analytics Tool

# 1. Raw User Data
raw_data = """
 Alice , ALICE@email.com , 24
 Bob , , 30
 CHARLIE, charlie@email.com, 24
 Diana, diana@gmail.com, 27
 Eve, eve@spam.com, 22
 Alice , ALICE@email.com , 24
"""

# 2. Clean Data using String Methods
users = []

for line in raw_data.strip().split("\n"):
    parts = line.split(",")

    name = parts[0].strip().title()
    email = parts[1].strip().lower()
    age = int(parts[2].strip())

    record = (name, email, age)

    # Remove duplicate records
    if record not in users:
        users.append(record)

print("\n1. CLEANED USER DATA")
for user in users:
    print(user)


# 3. Lists and List Comprehension
names = [user[0] for user in users]

# List methods
names.append("Frank")
names.sort()

# Find users with valid email
valid_users = [
    user[0] for user in users
    if user[1].count("@") == 1
    and "." in user[1].split("@")[1]
]

print("\n2. LIST PROCESSING")
print("All Names:", names)
print("Valid Email Users:", valid_users)


# 4. Tuples and Tuple Unpacking
CONFIG = (100, "Guest", "v1.2")

max_users, role, version = CONFIG

print("\n3. TUPLE CONFIGURATION")
print("Maximum Users:", max_users)
print("Role:", role)
print("Version:", version)
print("Count:", CONFIG.count("Guest"))
print("Index:", CONFIG.index("v1.2"))


# 5. Sets and Set Operations
domains = {
    user[1].split("@")[1]
    for user in users
    if user[1].count("@") == 1
    and "." in user[1].split("@")[1]
}

banned_domains = {"spam.com", "fake.com"}

safe_domains = domains.difference(banned_domains)
blocked_domains = domains.intersection(banned_domains)

print("\n4. SET OPERATIONS")
print("All Domains:", domains)
print("Safe Domains:", safe_domains)
print("Banned Domains:", blocked_domains)


# 6. Dictionaries and Dictionary Comprehension
user_ages = {
    user[0]: user[2] for user in users
}

age_category = {
    name: age > 25
    for name, age in user_ages.items()
}

print("\n5. DICTIONARY REPORT")

for name, status in age_category.items():
    print(name, "Over 25:", status)


print("\nData Analysis Completed!")
