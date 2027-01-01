def outer_func(name):
    def inner_func(age):
        print(f"Your name is {name} and {age}")
    inner_func(20)
    
outer_func("Dakshin")
outer_func("Sandesh")