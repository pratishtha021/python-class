#numbers and strings
number = round(9.542572, 3)   #3 le . pachi 3 ta chahiyara
print(number)

age =int(input("what is your age")) #you can pass integer only
print(age)

age =40
age +=10 #assignment operator (shortcut)
print(age)

#loop
count = 0
count +=2
count += 5

#string
greeting= "hello world"
print(greeting.upper())
print(greeting.lower())
print(greeting.title()) #first letter uppercase other lower
print(len(greeting)) # count number if space there it also count

print(greeting.strip())


#string datatype to be known

print(type("pari"))
print(type(3.14))
print(type(True))

# to check type or string checking
greeting= "hello world"
print(greeting.startswith("hello")) #true
print(greeting.startswith("Hello"))  #false kinaki capital H cha 
print(greeting.replace("hello", "python"))

print("hello"in greeting )


#indexing
name= "parijama"
print(name[3])
print(name[-2])

#slicing
name="my name is chingu"
print(name[2:6])
