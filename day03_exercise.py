full_name = "  kumar,   SARAVANAN  "

parts = full_name.split(",")
print(parts)

last = parts[0].strip().title()
print(last)

first = parts[1].strip().title()
print(first)

print(f"{first} {last}")