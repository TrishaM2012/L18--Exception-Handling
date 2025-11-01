try:
    num1, num2 = eval(input("Enter two numbers, seperated by a comma:"))
    result = num1/num2
    print("Result is", result)
    
except ZeroDivisionError:
    print("The number cannot be divided by Zero!") 

except SyntaxError:
    print("Seperate the number with a comma e.g: num1 , num2")

except:
    print("Wrong Input!!")
    
else:
    print("No Exceptions!")

finally:
    print("This will execute no matter what!")
    