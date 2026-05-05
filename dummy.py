with open("codingal.txt", "w") as file:
    file.write("This is a dummy file for testing purposes.")

with open('codingal.txt', 'r') as file:
    data = file.readlines()
    print('words in the file are . . .')
    for line in data:
        word = line.split()
        print(word)


try:
    with open('new_file.txt', 'x') as new_file:
        pass
except FileExistsError:
    pass

import os
print('checking if the file exists . . .')
if os.path.exists('my_file.txt'):
    os.remove('my_file.txt')
else:
    print('the file does not exist')

with open('my_file.txt', 'w') as my_file:
    my_file.write('hi i am a dummy file')

if os.path.exists('my_file.txt'):
    os.remove('my_file.txt')
if os.path.isdir('folder'):
    os.rmdir('folder')
    


# creating the output file
outputFile = open('Rithvik.txt', "w")

# reading the input file
inputFile = open('Repeated.txt', "r")

# holds lines already seen
lines_seen_so_far = set()
print("Eliminating duplicate lines....")
# iterating each line in the file
for line in inputFile:

	# checking if line is unique
	if line not in lines_seen_so_far:

		# write unique lines in output file
		outputFile.write(line)

		# adds unique lines to lines_seen_so_far
		lines_seen_so_far.add(line)		


inputFile.close()
outputFile.close()






# Reading data from file1
with open('Codingal.txt') as fp:
	data1 = fp.read()

# Reading data from file2
with open('sample_doc.txt') as fp:
	data2 = fp.read()

# Merging 2 files
# To add the data of file2
# from next line
data1 += "\n"
data1 += data2
print("Merging two files....")
with open ('Mergeddude.txt', 'w') as fp:
	fp.write(data1)

