def smallest_average(person1: dict, person2: dict, person3: dict):
    personList=[person1,person2,person3]
    for person in personList:
        person["average"]=(person["result1"]+person["result2"]+person["result3"])/3

    min = personList[0]["average"]
    for person in personList:
        if person["average"]<min:
            min=person["average"]
            minperson=person
    return minperson

person1 = {"name": "Mary", "result1": 2, "result2": 3, "result3": 3}
person2 = {"name": "Gary", "result1": 5, "result2": 1, "result3": 8}
person3 = {"name": "Larry", "result1": 3, "result2": 1, "result3": 1}

print(smallest_average(person1, person2, person3))
