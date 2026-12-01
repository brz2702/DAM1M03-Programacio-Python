#paràmetres per omissió

def default_values(value1, value2 = "Default Value", value3 = "Vaule3's value"):
    print(value1, value2, value3, sep="\n")

default_values("Value 1", value3 = "Modified Value")

#paràmetres arbitraris

def average_function(*variable):
    sum = 0
    for i in range(len(variable)):
        sum += variable[i]
    average = sum / len(variable)
    print("Average = ", average)

average_function(1,2,3,4,5,6,7,8,9)

def fourth_function(variable1, **variable2):
    print("Value 1: ", variable1)
    print("Value 2: ", variable2)
    print(type(variable2))

fourth_function("value1", key1 = "Value 1", key2 = "Value 1")