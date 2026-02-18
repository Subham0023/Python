#methods of dictionary

marks={
    "harry":20,
    "subham":100,
    "rohan":60
                  }

print(marks.items())

print(marks.keys())

print(marks.values())

print(marks.update({"harry":34}))#we also can modify using this meethod

print(marks.update({"raghav":74}))#we also can add using this meethod


print(marks.get("harry"))

"""difference between this and below statement is that if some element is not present this gives us
none value as output while as other one gives as error as output"""

print(marks["harry"])


