#Assignment: Branching


#input prompt.
hours = int(input("Enter the KW hours used: "))

#rate given
rate1 = 7.633 / 100
rate2 = 9.259 / 100

#if else statement included(branching concept used)
if hours <= 1000:
    total = hours * rate1
else:
    total = (1000 * rate1) + ((hours - 1000) * rate2)

#print statement showing amount owed in dollars.
print("Amount owed is $", total)

