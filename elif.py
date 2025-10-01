orpand_1=int(input('Enter the First orpand: '))
orpand_2=int(input('Enter the First orpand: '))
operator=input('Enter the oprtator (+,-,*,/): ')

if operator=='+':
    print(orpand_1 + orpand_2)
elif operator=='-':
    print(orpand_1 - orpand_2)
elif operator=='*':
    print(orpand_1 * orpand_2) 
elif operator=='/':
    print(orpand_1 / orpand_2) 
else: 
    print('Thanks you')