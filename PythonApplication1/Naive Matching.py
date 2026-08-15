def Naive_String_Matcher(T,P): #defining a funtion
    n= len(T) #getting lengths of T
    m=len(P) #getting lengths of P

    for s in range (n-m+1): #+1 to check till the last character
        if T[s:s + m] == P[0:m]:  #substring comparison between T (text) and P (pattern) #T[s+1, s+m] is starting at s+1 and ending at s+m, pyhton uses o-index

            print ("Pattern occurs with shift", s) #printing the result


print (Naive_String_Matcher("there is a theory that the theater is there", "the"))



#outputs:
"""Pattern occurs with shift 0
Pattern occurs with shift 11
Pattern occurs with shift 23
Pattern occurs with shift 27
Pattern occurs with shift 38
None"""