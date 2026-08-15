import random


#hill climbing
def hill_climb(f, x_start,step_size, max_iteration):

    currentX=x_start #starting at a given point
    currentF= f(currentX) #this is giving what the f of curent x
    
    print(f"starting X is: {currentX}, f(x)= {currentF}") #store each step

    for i in range (max_iteration): #iterate throughs
        #evalute what the current left and rigth x is
        xLeft= currentX - step_size
        xRight= currentX + step_size

        #getting what the funtion is at the left/right of x
        fLeft= f(xLeft) 
        fRight=f(xRight)


        #store and print to track
        print(f" current x is: {currentX}, current f is: {currentF}")
        print(f" left of x is: {xLeft}, f(x)= {fLeft}")
        print(f" Right of x is: {xRight}, f(x)= {fRight}")


        #look at the funtion values then move tot he best neighbor
        if fLeft > currentF:
            currentX=xLeft
            currentF=fLeft

        elif fRight>currentF:
            currentX=xRight
            currentF=fRight

        else: #stop moving if there is no best neighbor
            print (f"No improvemnets found, stopping at x = {currentX}, f(x)= {currentF}")
            break

    return currentX, currentF #returning so the loop doesn't keep running

#passing the funtion to maximize 

def f(x):
    return -1 *(x-3)**2+9




#testing
print( "Test 1, starting at 0 with step size=0.1: ")
x_start= 0
step_size=0.01
max_iteration=100 #will run for 100 max

xMax,fMax=hill_climb(f,x_start,step_size, max_iteration)

print (f"Final result: x= {xMax}, f(x)= {fMax}")


print("Test 2, starting at 0 with step size=0.01: ")
x_start = 0
step_size = 0.01
max_iteration = 100
xMax, fMax = hill_climb(f, x_start, step_size, max_iteration)
print(f"Final result: x = {xMax}, f(x) = {fMax}")


print("Test 3: Random start between 0 and 6, step_size = 0.5")
x_start = random.uniform(0, 6)
step_size = 0.5
max_iteration = 100
xMax, fMax = hill_climb(f, x_start, step_size, max_iteration)
print(f"Final result: x = {xMax}, f(x) = {fMax}")




