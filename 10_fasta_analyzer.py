sequences = {}
seq = ""
dna = ""

with open("sequences.fasta") as file:
    for line in file:
        line = line.strip()

        if line.startswith(">"):

            if dna != "":
                sequences[seq] = dna

            seq = line[1:]
            dna = ""

        else:
            dna = dna + line

    sequences[seq] = dna

    print(sequences)
    longest_length = 0
    longest_seq = ""
    for seq in sequences:
     dna = sequences[seq]
     length = len(dna)
     gc_count = dna.count("G") + dna.count("C")
     gc_content = round((gc_count / length) * 100, 2)
     

     print(seq, length, gc_content)
     if length > longest_length:
        longest_length = length
        longest_seq = seq
    print("Longest sequence:", longest_seq)
    print("Length:", longest_length)
