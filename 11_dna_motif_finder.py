dna = input("Enter DNA sequence: ").upper()
motif = input("Enter motif: ").upper()
length = len(dna)
print("DNA Length:",length)
count=0
invalid_bases = [] 
for base in dna:
   if base not in "ATGC":
      invalid_bases.append(base)
if invalid_bases:
   print("Invalid bases found:", invalid_bases)
else:
   print("No invalid bases found.")

for i in range(0, len(dna) - len(motif) + 1):
   if dna[i:i+len(motif)] == motif:
     print("Motif found at position:", i)
     count += 1

print("Total occurrences",count)