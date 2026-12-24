# DWP AI & Cloud Internship
# Author: Maheera Nabeel Rana
# Week 1 - Python for Data and Algorithmic Thinking
# Day 1 - Python Fundamentals


# ==========================================
# LESSON 1: PYTHON LISTS
# ==========================================

print("\n--- Python Lists ---")

cpu_usage = [25, 45, 80, 65, 90]

# Original list
print("Original list:", cpu_usage)

# Accessing elements
print("First server:", cpu_usage[0])
print("Third server:", cpu_usage[2])
print("Last server:", cpu_usage[-1])

# Adding an element
cpu_usage.append(55)
print("After adding:", cpu_usage)

# Updating an element
cpu_usage[0] = 30
print("After updating:", cpu_usage)

# Removing an element
cpu_usage.remove(45)
print("After removing:", cpu_usage)

# Sorting the list
cpu_usage.sort()
print("After sorting:", cpu_usage)

# Basic data analysis
print("Highest CPU usage:", max(cpu_usage))
print("Lowest CPU usage:", min(cpu_usage))
print("Total CPU usage:", sum(cpu_usage))
print("Total servers:", len(cpu_usage))

average = sum(cpu_usage) / len(cpu_usage)
print("Average CPU usage:", average)


# ==========================================
# LESSON 2.1: CREATING DICTIONARIES
# ==========================================

print("\n--- Python Dictionaries ---")

servers = {
    "Server1": 25,
    "Server2": 45,
    "Server3": 80,
    "Server4": 65,
    "Server5": 90
}

print("Original dictionary:", servers)

# Accessing dictionary values
print("First server:", servers["Server1"])
print("Third server:", servers["Server3"])
print("Fifth server:", servers["Server5"])


# ==========================================
# LESSON 2.2: ADDING DICTIONARY ENTRIES
# ==========================================

print("\n--- Adding Dictionary Entries ---")

servers["Server6"] = 70
print("After adding Server6:", servers)

servers["Server7"] = 55
print("After adding Server7:", servers)


# ==========================================
# LESSON 2.3: UPDATING DICTIONARY ENTRIES
# ==========================================

print("\n--- Updating Dictionary Entries ---")

servers["Server1"] = 35
servers["Server3"] = 95

print("After updating:", servers)


# ==========================================
# LESSON 2.4: REMOVING DICTIONARY ENTRIES
# ==========================================

print("\n--- Removing Dictionary Entries ---")

# Using del
del servers["Server2"]
print("After removing:", servers)

# Using pop
removed_usage = servers.pop("Server7")

print("Removed value:", removed_usage)
print("After pop:", servers)

# Demonstrating clear using a separate dictionary
test_servers = {"Server8": 50, "Server9": 60}

test_servers.clear()
print("After clear:", test_servers)


# ==========================================
# LESSON 2.5: DICTIONARY METHODS
# ==========================================

print("\n--- Dictionary Methods ---")

print("Keys:", servers.keys())
print("Values:", servers.values())
print("Items:", servers.items())

# Safely retrieving values
print("Server3:", servers.get("Server3", 0))
print("Server10:", servers.get("Server10", 0))

# Checking whether keys exist
print("Server1 exists:", "Server1" in servers)
print("Server10 exists:", "Server10" in servers)

# Data analysis using dictionaries
print("Highest CPU usage:", max(servers.values()))
print("Lowest CPU usage:", min(servers.values()))
print("Total CPU usage:", sum(servers.values()))
print("Total servers:", len(servers))

average = sum(servers.values()) / len(servers)

print("Average CPU usage:", average)


# ==========================================
# LESSON 2.6: LOOPS AND CONDITIONS
# ==========================================

print("\n--- Python For Loops ---")

numbers = [10, 20, 30, 40]

for number in numbers:
    print(number)


# Looping through dictionaries

print("\n--- Server Monitoring ---")

for name, usage in servers.items():
    print(name, "CPU usage:", usage, "%")


# Conditional statements

print("\n--- High CPU Usage Alerts ---")

for name, usage in servers.items():
    if usage >= 80:
        print(name, "has high CPU usage!")


# Multiple conditions

print("\n--- Server Status ---")

for name, usage in servers.items():

    if usage >= 80:
        print(name, "Critical")

    elif usage >= 60:
        print(name, "Warning")

    else:
        print(name, "Normal")


# ==========================================
# LESSON 3.1: CREATING SETS
# ==========================================

print("\n--- Python Sets ---")

cpu_readings = {25, 45, 80, 45, 90, 25}

print("CPU readings:", cpu_readings)


# ==========================================
# LESSON 3.2: ADDING SET ELEMENTS
# ==========================================

cpu_readings.add(60)

print("After adding:", cpu_readings)

# Adding a duplicate
cpu_readings.add(80)

print("After adding duplicate:", cpu_readings)


# ==========================================
# LESSON 3.3: REMOVING SET ELEMENTS
# ==========================================

cpu_readings.remove(45)

print("After removing:", cpu_readings)

# Safely removing a nonexistent element
cpu_readings.discard(100)

print("After discard:", cpu_readings)


# ==========================================
# LESSON 3.4: SET OPERATIONS
# ==========================================

print("\n--- Set Operations ---")

group_a = {"Server1", "Server2", "Server3"}
group_b = {"Server2", "Server3", "Server4"}

# Union
print("Union:", group_a.union(group_b))

# Intersection
print("Intersection:", group_a.intersection(group_b))

# Difference
print("Difference:", group_a.difference(group_b))


# ==========================================
# LESSON 3.5: REMOVING DUPLICATES
# ==========================================

print("\n--- Removing Duplicates ---")

readings = [25, 45, 25, 80, 45, 90]

unique_readings = set(readings)

print("Original readings:", readings)
print("Unique readings:", unique_readings)

# Converting a set back into a list
unique_list = list(unique_readings)

print("Unique list:", unique_list)


# ==========================================
# END OF DAY 1
# ==========================================

print("\n--- Day 1 Python Exercises Completed ---")