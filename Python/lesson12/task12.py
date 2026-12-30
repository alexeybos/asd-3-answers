
class BinarySearch:
    def __init__(self, arr):
        self.array = arr
        self.Left = 0
        self.Right = len(arr) - 1
        self.result = 0
        if len(arr) == 0:
            self.Right = 0
            self.result = -1

    def Step(self, N: int):
        if self.GetResult() != 0:
            return
        mid: int = (self.Right + self.Left) // 2
        if N == self.array[mid]:
            self.result = 1
            return

        if N > self.array[mid]:
            self.Left = min(mid + 1, self.Right)
        else:
            self.Right = max(mid - 1, self.Left)

        if self.Left == self.Right or (self.Right - self.Left) == 1:
            if self.array[self.Left] == N or self.array[self.Right] == N:
                self.result = 1
            else:
                self.result = -1


    def GetResult(self) -> int:
        return self.result

def GallopingSearch(arr, val: int) -> bool:
    i: int = 1
    cur_i: int = 0
    while cur_i < len(arr) - 1 and arr[cur_i] <= val:
        if arr[cur_i] == val:
            return True
        i = i + 1
        cur_i = 2 ** i - 2
        if cur_i >= len(arr):
            cur_i = len(arr) - 1
        if arr[cur_i] == val:
            return True

    bs: BinarySearch = BinarySearch(arr[(2 ** (i - 1) - 2) + 1:cur_i + 1])
    while bs.GetResult() == 0:
        bs.Step(val)
    return bs.GetResult() == 1




