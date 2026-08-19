seq=input("Enter DNA sequence: ")
RNA=""
for ch in seq:
    if ch=="T":
        RNA=RNA+"U"
    else:
        RNA+=ch

print("RNA sequence: ",RNA)
        