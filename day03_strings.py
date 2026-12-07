
# Day 3: strings - cleaning a messy customer record

raw_name  = "   sARAVANAN    kumar  "
raw_email = "  Saravanan.K@GMAIL.com "
raw_phone = "+91-98765 43210"
cust_id   = "4521"


# 1. Name: trim, fix inner spaces, title case
print(raw_name.strip().title())         # 'Saravanan    Kumar' (inner spaces remain!)
name = " ".join(raw_name.split()).title()
print(name)                             # 'Saravanan Kumar'


# 2. Email: trim, lowercase, then pull out the domain
email = raw_email.strip().lower()
print(email)
domain = email.split("@")[1]
print(domain)

print(email,"| domain:" , domain)
print("valid email?", "@" in email)

#Practice - tested if anyother email address which is not part of email.
emai_id = "s2@s2analytics.com"
domain1 = emai_id.split("@")[1]
print(domain1)
print("valid email?", domain in emai_id)



# 3. Phone: keep digits only, then mask all but the last 4
phone = raw_phone
print(phone)

phone1 = raw_phone.replace("+91","").replace("-","").replace(" ","")
print(phone1)               #extract only 10digit phone number from raw_phone 9876543210

masked = "X" * (len(phone) - 4) + phone[-4:]
print(phone,"->",masked)

# 4. Customer ID: pad to 8 digits
print(cust_id.zfill(8))

# 5. Put it together
print(f"{name} | {email} | {masked} | CUST - {cust_id.zfill(8)}")

