#list

names=["pari","ram",1,2,3,True,False]
print(names[-1]) 

print("Before:")
print(names)

names[1]="shyam"
print("After:")
print(names)

#
fruit=["kiwi","orange","apple","watermelon","pineaaple"]
fruit.append("ram") #last ma add
fruit.insert(3,"sita")
fruit.pop(1)
print(len(fruit))
print(fruit.index("apple"))       #to know position
print(fruit.count("orange"))
print(fruit.sort())
fruit.reverse()
print(fruit)


#TUPLES
names=("kiwi","orange","apple","watermelon","pineaaple")
print(names[2]) #apple
print(names.index("apple"))  #2
print(names.count("apple"))  

#DICTIONARY
names= {
    "subhanaam" : "pari" ,
    "gotra" :  "upamanyu" ,
    "umer": 22 ,
    "swabhab" : "kuchupuchu"
    }
print(names)
print(names["umer"]) #cha ki nai
print(names.get("gotra")) #upamanyu
print(names.get("japan")) #none

names["gotra"] ="kashyap" #replace 1 ta 1 ta change garnu parda
print(names)

names.update({
    "status" :"single" ,
    "drink" : "rum"
})
print(names) #EKAICHOTI DHER UPDATE GARDA multiple addiction garna


print(names.keys())  # dict_keys(['subhanaam', 'gotra', 'umer', 'swabhab', 'status', 'drink'])
print(names.items())  # euta tuple arko list
#dict_items([('subhanaam', 'pari'), ('gotra', 'kashyap'), ('umer', 22), ('swabhab', 'kuchupuchu'), ('status', 'single'), ('drink', 'rum')])

names_backup=names.copy #backup rakhya if faulty message dher aayo bhane
print(names_backup)

#conditions

is_raining =True

if is_raining:
    print("everybody cares")
else:
    print("noboby cares")

password=input("Enteer password :")
if password == "python234":
   print("sahi jawab 7 crore")

else:
    print("sorry better luck next time")
 
#truthy and falsy

name =input("your name :")
if name:
     print(f"Hello,{name}!")

 #bool(0)
#bool("")
#bool([])
#bool(None)

#bool(1)