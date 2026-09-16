'''with open('pi_digits.txt') as file_object:
	contents = file_object.read()
print(contents.rstrip()) #rstrip removes any blank space to the right of the character'''

'''using the for loop so that i can examine each line from file
filename = 'pi_digits.txt'

with open(filename) as file_object:
	for line in file_object:
		print(line.rstrip())'''

#we're making a list form a file so that we can access part of the program later
filename = 'pi_digits.txt'

with open(filename) as file_object:
	lines = file_object.readlines() # this method takes each line and store them into a list

for line in lines:
	print(line.rstrip())

#single string containing all the digits
filename = 'pi_digits.txt'

with open(filename) as file_object:
	lines = file_object.readlines() 

pi_string = ''
for line in lines: #loop adds in pi_string each line and removes it from the newline characcter from each line
	pi_string += line.strip() #using rstrip() would get us 36 characters cuz of the spaces at the beginning of each line

print(pi_string)
print(len(pi_string))