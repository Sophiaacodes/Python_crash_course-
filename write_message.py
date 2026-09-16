filename = 'programming.txt' #the file gets created spontaneously in the same folder the py file is

'''with open(filename, 'w') as file_object: #'w' means writing mode 'r' means reading mode 'a' append mode and 'r+' reading and writing mode
	file_object.write('I am writing a message')
	file_object.write('\tThis message will appear next to the previous\n')
	file_object.write('This message will appear under the preious\n') #to make multiple string on their own line you need to write \n at the end of the sentence like in cpp
	file_object.write('\t this message will appear with tabs\n') '''

with open(filename, 'a') as file_object:
	file_object.write('This message will be appended\n') #to make multiple string on their own line you need to write \n at the end of the sentence like in cpp
	file_object.write('\t WHICH MEANS THAT IT WONT BE WRITTEN OVER THE PREVIOUS\n') 