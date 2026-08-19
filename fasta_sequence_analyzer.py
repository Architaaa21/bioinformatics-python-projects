Fasta = open("sample.fasta")
sequence = Fasta.read()
lines=sequence.split("\n")
dna = lines[1]
A = 0
T = 0
G = 0
C = 0
length=len(dna)
for nucleotide in dna:
    if nucleotide =="A":
        A +=1
    elif nucleotide =="T":
        T+=1
    elif nucleotide =="G":
        G+=1
    elif nucleotide =="C":
        C+=1

gc_content=(G+C)/len(dna)*100

print("seq length is ",length)
print("A count is",A)
print("T count is",T)
print("G count is",G)
print("C count is",C)
print("GC content is",gc_content)


    