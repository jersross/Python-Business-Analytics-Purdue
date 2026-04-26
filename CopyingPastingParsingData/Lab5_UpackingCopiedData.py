#Jered Ross, Abdul Wasay Khan
#Intro to Py Programming MGMT 58600
import pyperclip
import re


#Instead of using a dictionary here to show {Tango:0,etc}, we are using indexes in a list to 
#determine the index number associated with the supply line
supply_line = ["Tango", "Sierra", "Victor", "Foxtrot", "Xray",
                "Hotel", "Delta", "Romeo", "India", "Echo"]
#this is our function to grab grab the supply line using the index
def get_supply_name(line_num):
    return supply_line[line_num]

#grabs whatever is copied in the clipboard
text = str(pyperclip.paste())
#The regex captures the supply line digit after H, then captures the part number which is 4 digits
# ^# ignores any characters until the #
# #\d captrues the quantity after the #
pattern = re.compile(r'H(\d)-\d{4}[^#]*#(\d+)')

#this searches the clipboard text and returns all matches found in the regex
#A match will be something like this (0, 50) aka a tuple. We wil use this tuple later on
matches = pattern.findall(text)

#here, we create a list of 10 zeroes
totals = [0] * 10
#in this for loop, we access each item in matches. Since each item is a tuple, we count
# -> the line digit and the tuple. In this loop we index totals using the line digit, which is a 0-9 digit
# from there, we add the units ordered to whichever 0 matches the index of our line digit (supply line)    
for line_digit, units in matches:
    totals[int(line_digit)] += int(units)

#lastly, we use the enumerate function to grab the index (i) and the total
# next we use the get_supply_name function and pass our index
# #the function returns the name of the supply line using our index        
for i, total in enumerate(totals):
    name = get_supply_name(i)
    print(f"Supply Line {name} ---> {total}")
