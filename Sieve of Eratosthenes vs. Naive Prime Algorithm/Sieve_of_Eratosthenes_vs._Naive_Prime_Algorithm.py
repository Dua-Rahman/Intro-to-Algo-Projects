import math 
import time
import matplotlib.pyplot as plt


#checks each number upto n by dividing it with each number 
#from 2 to n^(1/2)
def naivePrimeChecker(n):  
    primes=[]

    for num in range (2,n+1): #1 so it check upto n
        isPrime= True
        for i in range(2, int(math.sqrt(num))+1): #int to remove decimal and +1 to go upto the number
            if num % i==0:
                isPrime=False #if it is not prime then just end the loop
                break


        if isPrime: #if prime then add to the list
            primes.append(num)

    return primes


#uses boolean array to mark non-prime numbers, marks multiples of each prime
def sieveOFerastosthenes(n): 
    sieve= [True] * (n+1) #assumes each number 0-n is prime 

    sieve[0] = sieve [1] = False #0 and 1 are not primes
    for start in range (2, int(math.sqrt(n))+1): 
        #if a number has a factor bigger than its square root, 
        #it must have a smaller factor too — so we only need to check up to √n.
        if sieve[start]: #we only continue when the start is prime, if it's false then skip
            for i in range (start * start, n +1, start): #mark the multiples of the number false
                sieve[i]= False

    primes= [num for num, is_prime in enumerate(sieve) if is_prime]

    return primes



#plot them both
limit=500
nValues, naiveTimes,SieveTimes = benchmark_algorithms(limit)

