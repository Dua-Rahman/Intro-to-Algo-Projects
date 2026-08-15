

#creating a list of size 1000
n=1000

#initializing the list, -1 will be replaced with numbers as they are added
#-1 * 1000 is gonna become place holders for new enteries, outside funtion so doesn't reset
F=[-1] *n

F[0]= 1 #base case f[0] is set to -1 when 0!=1

def Factorial_Dynamic(N):

    if F[N]!=-1: # if factorial is already calculated and returns it 
        return F[N]

    #finds the last calculated factorial then calculates from there. Skips where F[N]=-1 
    #better performance
    
    #getting the last Fact, makinf sure it's not -1--uncalculated-- in the list
    last_Fact=0
    for i in range(N +1): #+1 to go upto N
        if F[i] != -1:
            last_Fact= i 

    #compute from last factorial--better processing
    new_Fact=F[last_Fact]
    for i in range (last_Fact +1, N +1): #last Fact to N
        new_Fact *= i
        F[i] = new_Fact #adding the new value to the list


    return F[N]
    


print (Factorial_Dynamic(5), F) #printing Fact + array
print (Factorial_Dynamic(5), F) #5! isn't recalculated and added to the list
print (Factorial_Dynamic(7), F)
print (Factorial_Dynamic(8), F)
  
