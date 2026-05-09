# What does the code below do? Write a comment explaining each line for Drawing 1.

n = int(input("Choose a number: ")) #This asks the user to input a number that will be treated as integer

# Drawing Example
##for row in range(n):    #for each character (or number in this case) in the range of whatever was inputted above
##    for column in range(row+1):     #for each character (or number in this case) in the range of whatever was inputted above + 1
##        print('*', end='')          #
##    print()

# Drawing 1
# YOUR CODE BELOW (feel free to comment out previous drawings to make newer ones more clear)
print("Pyramid of Stars")
for a in range(1,n):
    for k in range(n-a):
        print(" ",end="  ")
    for k in range(1,a):
        print('*',end="  ")
    for a in range(a, 0, -1):
        print('*',end='  ')
    print("\n")
    
    
    




print('Drawing 2')
counter = 0
if n%2:
    for row in range(n,1,-2):
        print((n-(n-counter))*(" "), end='')
        counter +=1

        for line in range(row):
            print('*',end='')
        print()

    for row in range(0,n,2):
        print((n-(n-counter))*(" "),end='')
        counter +=-1

        for column in range(row+1):
            print('*',end='')
        print()

else:
    for row in range(n,1,-2):
        print((n-(n-counter))*(" "),end="")
        counter+=1

        for line in range(row):
            print('*',end='')
        print()
    counter += -2
    for row in range(2,n,2):
        print((n-(n-counter))*(" "),end="")
        counter += -1

        for column in range(row+2):
            print('*',end='')
        print()


print('Drawing 3')

for row in range(n,-1,-1):
    for column in range(row+1):
        print('*',end='')
    print()


