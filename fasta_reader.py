Fasta = open("sample.fasta")
sequence = Fasta.read()
lines=sequence.split("\n")
dna = lines[1]
print(dna)