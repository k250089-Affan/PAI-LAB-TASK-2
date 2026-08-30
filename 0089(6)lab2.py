logs = ["INFO", "ERROR", "WARNING", "INFO", "ERROR", "INFO"]

counts = {}

for log in logs:

    if log in counts:
        counts[log] = counts[log] + 1
    else:
        counts[log] = 1

print("Log counts:")

for log in counts:
    print(log, "=", counts[log])

print("\nLog types:")
print(counts.keys())

most_frequent = max(counts, key=counts.get)

print("\nMost frequent log type:")
print(most_frequent)