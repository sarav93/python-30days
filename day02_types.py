# Day 2: data types and type conversion

# 1. The four basic types
quantity = 4
unit_price = 1250.50
product = "Inverter Battery"
in_stock = True

print(type(quantity), type(unit_price), type(product), type(in_stock))


# 2. Text that looks like a number (very common in CSVs and APIs)
price_text = "1,250.50"
print(type(price_text))

# Remove the comma, then convert to a number, like CAST(REPLACE(...))
price = float(price_text.replace(",",""))
price_1 = int(price)
print(type(price), price, price_1)

# 3. Now the maths works
gst_rate = 0.18
gst = price * gst_rate
total = price + gst

print(f"Price: ₹{price:,.2f}")      # '1,250.50'    comma + 2 decimals
print(f"Price: ₹{price}")           # '1250.5'      no formatting
print(f"Price: ₹{price:.2f}")       # '1250.50'     2 decimals, no comma
print(f"Price: ₹{price:.0f}")       # '1,250'       comma, rounded to a whole number

print(f"{0.18:.0%}")                # '18%'         shows a decimal as a percentage

print (0.1 + 0.2)                   # 0.30000000000000004, not 0.3

a = 0.1
b = 0.2
print ((float(f"{(a+b):.2f}")))


print ("10" + "5")
print (10 + 5)


print(bool(0), bool(""), bool("0") , bool("1"))