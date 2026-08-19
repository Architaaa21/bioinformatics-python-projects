# ==========================================
# Project 01: DNA Nucleotide Counter
# Author: Archita
# Date: 06-08-2026
# ==========================================

seq=input(" Enter DNA sequence: ").upper()
A=0
T=0
G=0
C=0

for nucleotide in seq:
    if nucleotide == "A":
        A+=1

    elif nucleotide=="T":
        T+=1

    elif nucleotide =="G":
        G+=1
    elif nucleotide == "C":
        C+=1

print("A =", A)
print("T =", T)
print("G =", G)
print("C =", C)

input("Press Enter to exit...")
