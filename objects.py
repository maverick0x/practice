''' OBJECTS
    (1) What is object
    (2) Iterable objects & RANGE
    (3) DICTIONARY
    (4) Error handling system
'''

import array
import math
from math import ceil, asin

print("==== What is object ====")
# An object has state and method properties
# Everything is object in python

print(type('Hello world'))
print(type(100))
print(True)
print(type(array))
print(type(math))

# Paradigm > Functional Programming & OOP
# OOP 4 CONCEPTS > Abstraction | Encapsulation | Inheritence | Polymorphism

result1 = math.ceil(97.7)
print("result1:", result1)

result2 = ceil(98.7)
print("result1:", result2)


print("==== Error handling system ====")
car_dict = dict(name="Toyota", year=2026, electric=True)

try:
    print("passed here")
    a = car_dict.speed
    result = car_dict["origin"]
    print("result:", result)
except Exception as err:
    print("General Error:", err)
# except AttributeError as err:
#     print("No speed found:", err)
else:
    print("Executed successfully without errors")
finally:
    print("Final closing logic")
