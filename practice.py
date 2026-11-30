ppg = [27.1, 30.4, 22.8]

total = 0
for p in ppg:
    total = total + p

print(f"Total: {total}")

highest = ppg[0]
for m in ppg:
    if m > highest:
        highest = m

print(f"Maximum: {highest}")

lowest = ppg[0]

for m in ppg:
    if m < lowest:
        lowest = m

print(f"Minimum: {lowest}")

avg = total / len(ppg)

print(f"Average: {avg:.1f}")
