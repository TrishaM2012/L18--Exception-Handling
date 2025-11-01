try:
   number = int(input("Enter a number:"))
   print("The value entered is", number)
   
except ValueError as ex:
    print("Exception:", ex)
    