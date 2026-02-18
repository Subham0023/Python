#to take input of naem and date and fill it in a letter format

name=input("Enter your name:")

date=input("Enter date:")

print(f'''Dear {name}
your are selected
{date}''')

#or

letter='''Dear <|Name|>,
you are selected!
<|Date|>'''

print(letter.replace("<|Name|>","Subham").replace("<|Date|>","20-10-2002"))