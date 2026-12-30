def outer_decorate(func):
    def inner_decorate(*args, **kargs):
        print("This is a line from the decorator\n")
        func(*args, **kargs)
        print("\nThis is another line from the decorator")
    return inner_decorate

@outer_decorate
def base():
    print("This is the base function")

base()