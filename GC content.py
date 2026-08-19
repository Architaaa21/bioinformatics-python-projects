seq=input("Enter DNA sequence : ").upper()
Gcount=0
Ccount=0
for nucleotide in seq:
    if nucleotide=="G":
        Gcount+=1
    elif nucleotide=="C":
        Ccount+=1
    nlen=len(seq)
    Total=Gcount + Ccount
    pr=Total/nlen
    Res=pr*100
print("GC content is",Res,"%")