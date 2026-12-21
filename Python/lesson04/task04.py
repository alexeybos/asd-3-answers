
def ArrayChunk(M: list[int]) -> int:
    if len(M) == 0:
        return 0
    while 1==1:
        supp_i: int = int(len(M)/2)
        n: int = M[supp_i] # 0
        i1: int = 0
        i2: int = len(M) - 1
        while 1 == 1:
            while M[i1] < n: # 2
                i1 += 1
            while M[i2] > n:
                i2 -= 1
            if i1 == i2 or (i1 == i2 - 1 and M[i1] < M[i2]):
                return supp_i
            if i1 == i2 - 1 and M[i1] > M[i2]:
                M[i1], M[i2] = M[i2], M[i1]
                break
            M[i1], M[i2] = M[i2], M[i1]
            if i1 == supp_i:
                supp_i = i2
            elif i2 == supp_i:
                supp_i = i1



