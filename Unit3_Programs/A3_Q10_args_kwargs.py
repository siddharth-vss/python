# Assignment 3 - Q10
# Demonstrate variable-length arguments using *args and **kwargs.

def show_args(*args):
    print("*args received:", args)
    for i, val in enumerate(args):
        print("  arg[{}]: {}".format(i, val))

def show_kwargs(**kwargs):
    print("**kwargs received:", kwargs)
    for key, val in kwargs.items():
        print("  {}: {}".format(key, val))

def show_both(*args, **kwargs):
    print("args:", args)
    print("kwargs:", kwargs)

print("--- *args ---")
show_args(10, 20, 30, 40)

print("\n--- **kwargs ---")
show_kwargs(name="Alice", age=22, course="MCA")

print("\n--- *args and **kwargs together ---")
show_both(1, 2, 3, city="Mumbai", country="India")

# -------Output-------
# --- *args ---
# *args received: (10, 20, 30, 40)
#   arg[0]: 10
#   arg[1]: 20
#   arg[2]: 30
#   arg[3]: 40
# --- **kwargs ---
# **kwargs received: {'name': 'Alice', 'age': 22, 'course': 'MCA'}
#   name: Alice
#   age: 22
#   course: MCA
# --- *args and **kwargs together ---
# args: (1, 2, 3)
# kwargs: {'city': 'Mumbai', 'country': 'India'}
