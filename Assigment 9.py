First_dna = input("Please enter the first DNA sequence: ")
second_dna = input("Please enter the second DNA sequence: ")
match_score = int(input("Enter the score for a match: "))
miss_score = int(input("Enter the score for a mismatch: "))
gap_score = int(input("Enter the score for a gap: "))

def score(a, b, match_score, miss_score, gap_score):
        if a == b:
                return match_score
        elif a == '-' or b == '-':
                return gap_score
        else: 
                return miss_score

def needleman(s1, s2, match_score, miss_score, gap_score):
        n = len(s1)
        m = len(s2)
        dp = [[0 for j in range(m + 1)] for i in range(n + 1)]
        for i in range(n +1):
                dp[i][0] =  gap_score * i
        for j in range(m + 1):
                dp[0][j] = gap_score * j
        for i in range(1, n + 1):
                for j in range(1, m + 1):
                        dp[i][j] = max(dp[i-1][j-1] + score(s1[i-1], s2[j-1], match_score, miss_score, gap_score),
                                       dp[i-1][j] + gap_score,
                                       dp[i][j-1] + gap_score)
# traceback
        i = n
        j = m 
        aligned_s1 = ""
        aligned_s2 = ""

        while i > 0 and j > 0:
                if dp[i][j] == dp[i-1][j-1] + score(s1[i-1], s2[j-1], match_score, miss_score, gap_score):
                        aligned_s1 = s1[i-1] + aligned_s1
                        aligned_s2 = s2[j-1] + aligned_s2
                        i -= 1
                        j -= 1
                elif dp[i][j] == dp[i-1][j] + gap_score:
                        aligned_s1 = s1[i-1] + aligned_s1
                        aligned_s2 = '-' + aligned_s2
                        i -= 1
                else:
                        aligned_s1 = '-' + aligned_s1
                        aligned_s2 = s2[j-1] + aligned_s2
                        j -= 1
        while i > 0:
                aligned_s1 = s1[i-1] + aligned_s1
                aligned_s2 = '-' + aligned_s2
                i -= 1
        while j > 0:
                aligned_s1 = '-' + aligned_s1
                aligned_s2 = s2[j-1] + aligned_s2
                j -= 1
        return dp[n][m], aligned_s1, aligned_s2
aligned_score, aligned_s1, aligned_s2 = needleman(First_dna, second_dna, match_score, miss_score, gap_score)
match_score_count = 0
gap_score_count = 0
miss_score_count = 0

for  i in range(len(aligned_s1)):
        if aligned_s1[i] == aligned_s2[i]:
                match_score_count += 1
        elif aligned_s1[i] == '-' or aligned_s2[i] == '-':
                gap_score_count += 1
        else:
                miss_score_count += 1
                
print("Match count:", match_score_count)
print("Gap count:", gap_score_count)
print("Mismatch count:", miss_score_count)


print("Aligned first sequence:", aligned_s1)
print("Aligned second sequence:", aligned_s2)
print("Optimal score:", aligned_score)
