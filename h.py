message = 'hello world\'bobby bobby'
print(len(message))
print(message[4])

print(message[0:5])

# we can use to print eveery thing in upper case and .lower for low #
print(message.upper()
      )
 
 # we cab use this command to count a specific word #
print(message.count('bobby'))
       
#replace method to replace a word#
print(message.replace('world', 'alice'))

#another method#
message1 = '2nd world'
message1 = message1.replace('world', 'alice')
print(message1)

# now to combine 2 strigns together #

greeting = 'hello'
name = 'ribash'
message2 = greeting + ' ' + name

print(message2)

#much more clean way to do it #
greet = 'Namaste'
nam='Ribash'
message3 ='{}, {}. Welcome!'.format(greet,nam)
print(message3)

# or you can use f string method #
message4 = f'{greet}, {nam.upper()}. Welcome!'
print(message4)

# help full way to use help function to get the information about the methods #
print(help(str))
# or to find specific commands details #
print(dir(str.format))
