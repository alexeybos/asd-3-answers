
def SelectionSortStep( arr, i: int ) -> None:
    if arr is None or len(arr) <= i:
        return
    min_idx = i
    min_value = arr[min_idx]
    for j in range(i + 1, len(arr)):
        if arr[j] < min_value:
            min_idx = j
            min_value = arr[min_idx]
    arr[i], arr[min_idx] = arr[min_idx], arr[i]

def BubbleSortStep( arr ) -> bool:
    res: bool = True
    if len(arr) <= 1:
        return res
    for i in range(1, len(arr)):
        if arr[i] < arr[i - 1]:
            arr[i], arr[i - 1] = arr[i - 1], arr[i]
            res = False
    return res




