import random


#funtion for matrix multiplication that 
#will count multiplications and addition in each entry
def MatrixMultiplication(A,B):
    n=len(A) 
    #A and B are square (nxn) matrices
    C=[[0.0 for _ in range(n)] for _ in range (n)] 


    #initializing the count for multiplication and addition for each entry
    countMultiplication=0
    countAddition=0


    #code for matrix Multiplication
    for i in range (n): #going through the rows of A
        for j in range(n): #going through the rows of B
            for k in range (n):
                C[i][j] += A[i][k] * B[k][j]  # Multiply and add
                countMultiplication += 1  # Count the multiplication
                if k != 0:  # Only count additions after the first multiplication becuase n-1
                    countAddition += 1  # Count the addition

    return C, countAddition, countMultiplication


#funtion to generate random nxn matrices
def generate_random_matrix(n):
    return [[random.randint(0,10) for _ in range (n)] for _ in range (n)] #generating matrices of random integers from 0-10


#Test the code out with matrices of 1x1,10x10, & 100x100 matrices
matrices= [1,10,100]

for size in matrices:
    A=generate_random_matrix(size)
    B=generate_random_matrix(size)

    C,multiplications,additions= MatrixMultiplication(A,B)



    #printing out the results:

    print (f"{size} x {size}")
    print (f"{multiplications}")
    print (f"{additions}")
    #these will print the size, multiplications and additions of matrices


"""
 Big Notation Complexity and Comparison with basic operations:
 the big O complexity is O(n^3). This is because each loop runs n times. 
 The first loop of nxn matrix for a runs n times so does the matrix B, and the resulting matrix c. 
 Thus, the total number of iterations is nxnxn=3

 The total number of basic operations performed by each iteration is 2-multiplication and addition.
 This makes the basic operations count to 2n^3.
"""


