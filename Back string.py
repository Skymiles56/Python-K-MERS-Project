def lcf(s1, s2):
    rows = [[0] * (len(s2)+1 ) for _ in range(len(s1)+1)]

    for i in range(1,len(s1)+1):
        for j in range(1, len(s2) + 1):
            if s1[i-1] == s2[j-1]:
                rows[i][j] = rows[i - 1][j-1] +1 
            else:
                rows[i][j] = max(rows[i-1][j], rows[i][j-1])
    return rows
s1 = input("Please enter a sequence string: ")
s2 = input("Please enter another sequence string to compare: ")

rows = lcf(s1,s2)
i = len(s1)
j = len(s2)
lcs = "" 
while i > 0 and j > 0:
    if s1[i-1] == s2[j-1]:
        lcs = s1[i-1] + lcs
        i -=1
        j -=1
    elif rows[i-1][j] > rows[i][j-1]:
        i -= 1
    else:
        j -= 1 
print(lcs)            

