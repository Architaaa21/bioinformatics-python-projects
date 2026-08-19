seq = input("Enter DNA sequence: ")
pattern = input("Enter pattern: ")
count=0
for i in range(len(seq) - len(pattern) + 1):
    if seq[i:i+len(pattern)] == pattern:
        count+=1
print("pattern was found",count,"times")
