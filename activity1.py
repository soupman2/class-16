def fruit(item,msg1="we need", msg2="1kg of fruit everytime"):
    """ this is example of default argument"""
    print(msg2)
    print(msg1,item)

item=input("enter required fruit: ")
fruit(item)
print(fruit.__doc__)