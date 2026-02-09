# python dictionary 
person = {
    "firstname" : "Eric" ,
    "lastname" : "Toyianka" ,
    "age" : 18 ,
    "colors" : ["blue" , "green"] ,
    "salary" : 50000
}
# show output 
print(person)

# print age 
print(person["age"])

# print salary 
print(person["salary"])

# Add new key value 
person["passport"] = "B008Hn"

# show output 
print(person ["passport"])

# change age to 34 
person ["age"] = 34
# show output 
print(person)

# delete lastname 
del person["lastname"]

# show output 
print(person)