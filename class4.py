#loop
names=["ram","sita","ita"]
for name in names:
  print(f"Hello, {name}")
  print(f"bye, {name}")
print("hello")

fruits=["apple","mango","banana","kiwi","mango"]

for fruit in fruits:
  upper =fruit.title()
  length=len(fruit)
  print(f"the word {upper} consists of {length}lettes")
  print("done")


  #scores=[12,12,13,141,14]
  #for score in scores:
   # if score > 20

    #range
for i in range(5):
    print(f"Round {i}") #Round 0
#Round 1
#Round 2
#Round 3
#Round 4

for i in range(1,6):
    print(f"5 * {i} = {5 * i}")        #5 * 1 = 5 5 * 2 = 10 5 * 3 = 15 5 * 4 = 20 5 * 5 = 25


#accumulator
prices=[10,20,30,40,50]
total=0
for price in prices:
    total+= price
    print (total)

print(f"final price={total}")


# find maximum 
numbers=[122,23,32,223,3223]
biggest= numbers[0]
for n in numbers:
   if n > biggest:
      biggest =n
print(f"Biggest :{biggest}")

countdown=5
while countdown > 0:
   print(f"you do or.....")
   print("you die")
   countdown-=1

#password check

# secret ="youdie"
# guess=input(" password :")

# while guess != secret:
#    print("wrong password")
#    guess = input("password :")
#    print ("access granted")

   fruits=["apple","mango","banana","kiwi","mango"]
   for fruit in fruits:
      if fruit=="mango":
         break
print(fruit)

