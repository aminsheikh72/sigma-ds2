# def decorator(func):
#     def wrapper(a,b):
#         print("Hello I am Before")
#         func(a,b)
#         print("Hello I am After")
#     return wrapper


# @decorator
# def add(a,b):
#     print(a + b)
    
# add(10,20)

# def login_required(func):
#     def wrapper(is_logged_in):
#         if is_logged_in:
#             return func(is_logged_in)
#         else:
#             print("Please login first!!")
#     return wrapper
    


# @login_required
# def dashboad(is_logged_in):
#     print("Welcome to dashboad")

# dashboad(False)