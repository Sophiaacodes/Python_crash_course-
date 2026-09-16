'''try:
	print(5/0)
except ZeroDivisionError: #thi si a way to handle errors that are not working 
	print("you can't devide by 0")'''

#you can use it to prevent crashes in the program
print("Give me two numbers, and I'll divide them.")
print("Enter 'q' to quit")

while True:
	first_number = input("\nFirst number: ")
	if first_number == 'q':
		break
	second_number = input("Second number: ")
	if second_number == 'q':
		break
	'''
	answer = int(first_number)/int(second_number)
	print(answer)

	!!!now if the program gets a 0 as second_number it will break'''
	try:
		answer = int(first_number)/int(second_number)
	except ZeroDivisionError:
		print("you can't devide by 0")
	else:
		print(answer)
