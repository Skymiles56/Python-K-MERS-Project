n= 4
m = 4
down = [[1, 0, 2, 4, 3,],
        [4, 6, 5, 2, 1,],
        [4, 4, 5, 2, 1,],
        [5, 6, 8, 5, 3,]]

right = [[3, 2, 4, 0,],
        [3, 2, 4, 2,],
        [0, 7, 3, 3,],
        [3, 3, 0, 2,],
        [1, 3, 2, 2,]
]
#fills in the first colums using down going down
def Manhattan_tourist(n,m,down,right):
        s = [[0] * (m+1) for _ in range(n+1)]
        for i in range(1, n +1):
                s[i][0] = s[i-1][0] + down [i-1][0]
  # fills int he tabling using right going right from the first collum 
        for j in range (1,m+1):
                s[0][j] = s[0][j-1] + right[0][j-1]
               

        #filling in the rest of the of table using down and right
        for i in range(1, n+1):
                for j in range(1, m+1):
                        from_top = s[i-1][j] + down[i-1][j]
                        from_left = s[i][j-1] + right[i][j-1]
                        s[i][j] = max(from_top, from_left)
        return s[n][m]
print("The maximum Manhattan Tourist is:",Manhattan_tourist(n,m,down,right))