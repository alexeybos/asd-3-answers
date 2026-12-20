
def InsertionSortStep( array, step: int, i: int ):
    if array is None or i >= len(array) or i + step > len(array):
        return
    next_i: int = i + step
    while next_i < len(array):
        next_j = next_i
        while next_j > i and array[next_j] < array[next_j - step]:
            array[next_j], array[next_j - step] = array[next_j - step], array[next_j]
            next_j -= step
        next_i += step

def KnuthSequence( array_size: int ):
    if array_size <= 0:
        return []
    result: list[int] = [1]
    while result[-1] <= array_size:
        next_step: int = result[-1] * 3 + 1
        if next_step < array_size:
            result.append(next_step)
        else:
            return result[::-1]



