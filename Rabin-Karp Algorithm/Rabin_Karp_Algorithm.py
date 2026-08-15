#radix d notation name

s="DUA"
radix=128
total = 0 
count = 0

for i in s:
    total= total + ord(i) * radix **count
    count +=1

print (total)

