
# Task 2: Create logger_decorator

import logging

# One-time logging setup
logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log", "a"))


def logger_decorator(func):
    def wrapper(*args, **kwargs):
        # Call the original function and store its return value
        result = func(*args, **kwargs)

        # If there are positional arguments, show them as a list.
        # If not, show "none".
        positional_parameters = list(args) if args else "none"

        # If there are keyword arguments, show them as a dictionary.
        # If not, show "none".
        keyword_parameters = kwargs if kwargs else "none"

        # Write information to decorator.log
        logger.log(logging.INFO, f"function: {func.__name__}")
        logger.log(
            logging.INFO, f"positional parameters: {positional_parameters}")
        logger.log(logging.INFO, f"keyword parameters: {keyword_parameters}")
        logger.log(logging.INFO, f"return: {result}")

        # Return the original function's result
        return result

    return wrapper

# Task 3: Function with no parameters and no return value


@logger_decorator
def say_hello():
    print("Hello, World!")


say_hello()

# Example test function


@logger_decorator
def add_numbers(a, b):
    return a + b


# Example calls
add_numbers(3, 5)
add_numbers(a=10, b=20)
add_numbers(7, b=8)

# Task 4: Function with variable positional arguments


@logger_decorator
def positional_args_function(*args):
    return True


# Task 5: Function with variable keyword arguments

@logger_decorator
def keyword_args_function(**kwargs):
    return logger_decorator


# Task 6: Mainline code - call each decorated function

say_hello()

positional_args_function("apple", "banana", "orange")

keyword_args_function(name="Raz", course="Python", assignment=3)
