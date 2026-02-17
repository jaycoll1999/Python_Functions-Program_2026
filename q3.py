# 3. Write a lambda function to find the greatest of 2 numbers and call that function 

greater=lambda x,y:(x>y,x<y)
x=int(input('enter a number :'))
y=int(input('enter a number :'))

if greater(x,y)==(True,True):
       print(f"The x is greater {x}")

else:
    print(f"The y is greater {y} ")  


# print(greater(x,y))
    






