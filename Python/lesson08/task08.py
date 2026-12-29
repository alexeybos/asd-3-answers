
def MergeSort(arr):
    if len(arr) < 2:
        return arr
    arr1 = arr[:len(arr)//2]
    arr2 = arr[len(arr)//2:]
    sorted_arr1 = MergeSort(arr1)
    sorted_arr2 = MergeSort(arr2)
    result_arr: list[int] = []
    while len(sorted_arr1) > 0 and len(sorted_arr2) > 0:
        if sorted_arr1[0] < sorted_arr2[0]:
            result_arr.append(sorted_arr1.pop(0))
        else:
            result_arr.append(sorted_arr2.pop(0))
    result_arr.extend(sorted_arr1)
    result_arr.extend(sorted_arr2)
    return result_arr



