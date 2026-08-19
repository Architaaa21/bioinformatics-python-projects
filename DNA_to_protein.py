seq = input("Enter DNA sequence: ")
Protein=""
for i in range(0, len(seq), 3):
    codon = seq[i:i+3]
    if codon == "ATG":
        Protein+="M"
    elif codon == "GCT":
        Protein += "A"
    elif codon == "TAA":
        break

print("Protein seq is : ",Protein)


