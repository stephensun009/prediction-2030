import os

line = "2030: your fridge orders groceries, your car drives itself, and you still can't find the TV remote."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
