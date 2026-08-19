DNA=input("Enter sequence: ")
complement=""
for ch in DNA:
    if ch=="A":
        complement+="T"
    elif ch=="T":
         complement+="A"
    elif ch=="G":
        complement+="C"
    elif ch=="C":
        complement+="G"
revcomp=complement[:-1]
print("Reverse complement of given sequence is : ",revcomp)     
