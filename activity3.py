def cube(x):
    remainder=x%3
    if remainder==0:
        return x*x*x
    else:
        print("try with multiple of 3")

a=int(input("enter number(multiple of three is different): "))

print(cube(a))