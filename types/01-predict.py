def half(value):
    return value / 2

def double(value):
    return value * 2

def second(value):
    return value[1]

# TASK 1:
# 1. Predict what you think will happen with each of the following functions
# 2. Then, test it, and explain in your own words what is actually happening and why
# (feel free to comment out lines if you think they cause errors or crashes while testing)

print(half(22))
# Prediction: 11
# What actually happens and why: It prints 11.0, not 11. In Python, / always
# gives a float (decimal number), even when it divides exactly.

print(half("22"))
# Prediction: Error
# What actually happens and why: TypeError "22" is a string, and strings
# can't be divided. 

print(double(22))
# Prediction: 44
# What actually happens and why: It prints 44. 22 is an int, so * multiplies.

print(double("22"))
# Prediction: Error
# What actually happens and why: It prints 2222, with no error. "22" is a
# string, and * on a string repeats it.

print(second(22))
# Prediction: Error
# What actually happens and why: TypeError [1] asks for the item at index 1,
# but an int is a single value with no items inside it.

print(second(0x16))
# Prediction: Error
# What actually happens and why: TypeError  0x16 is the int 22, and you can't index an int.

print(second("22"))
# Prediction: 2
# What actually happens and why: A string is a sequence of
# characters, and index 1 is the second one. The result is the string "2".
