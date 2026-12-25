
def QuickSortTailOptimization(arr, left: int, right: int):
    while left < right:
        pivot = ArrayChunk(arr, left, right)
        if (pivot - left < right - pivot):
            QuickSortTailOptimization(arr, left, pivot - 1)
            left += 1
        else:
            QuickSortTailOptimization(arr, pivot + 1, right)
            right -= 1
    

def ArrayChunk(M: list[int], left: int, right: int) -> int:
    if len(M) == 0:
        return 0
    while 1==1:
        supp_i: int = int((right - left + 1) / 2) + left #int(len(M)/2)
        n: int = M[supp_i] # 0
        i1: int = left
        i2: int = right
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




