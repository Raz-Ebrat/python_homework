
# Task 2: A Decorator that Takes an Argument

def type_converter(type_of_output):
    def decorator(func):
        def wrapper(*args, **kwargs):
            x = func(*args, **kwargs)
            return type_of_output(x)

        return wrapper

    return decorator


# This function returns an integer,
# but the decorator converts the return value to a string.
@type_converter(str)
def return_int():
    return 5


# This function returns a string,
# but the decorator tries to convert it to an integer.
# This will cause a ValueError because "not a number" cannot become an int.
@type_converter(int)
def return_string():
    return "not a number"


# Mainline code

y = return_int()
print(type(y).__name__)  # This should print "str"

try:
    y = return_string()
    print("shouldn't get here!")
except ValueError:
    print("can't convert that string to an integer!")
