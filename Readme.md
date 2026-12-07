# Part 1: Positions and slicing (LEFT, RIGHT, SUBSTRING)
 
# text  =  " C   H   E   N   N   A   I "
# index:    0   1   2   3   4   5   6
# from end: -7  -6  -5  -4  -3  -2  -1

city = "CHENNAI"
print(city[0])      # C first character
print(city[-1])     # I last character
print(city[0:3])    # CHE positions 0,1,2 (stops before 3)
print(city[:3])     # CHE same as LEFT(city, 3)
print(city[-3:])    # NAI same as RIGHT(city, 3)
print(len(city))    # 7  same as LEN(city)


#---------------------------------------------------------------------------------------------------------------
# Part 2:   String methods, your cleaning tools
# Python	                    What it does	                        SQL / Alteryx equivalent
# .strip()	                Remove spaces from both ends	                    TRIM()
# .upper() / .lower()	         Change case	                            UPPER() / LOWER()
# .title()	                Capitalise each word	                     Alteryx TitleCase()
# .replace(a, b)	           Swap every a for b	                        REPLACE()
# .split(",")	             Break text into pieces	                   STRING_SPLIT, Text to Columns
# "x" in text	                Does it contain x?	                        LIKE '%x%'
# .startswith("x")	            Does it begin with x?	                    LIKE 'x%'
# .find("x")	             Position of x (-1 if missing)	                CHARINDEX()
# .zfill(8)	                    Pad with leading zeros	                RIGHT('00000000' + id, 8)
# "*" * 5	                    Repeat text: *****	                        REPLICATE('*', 5)
