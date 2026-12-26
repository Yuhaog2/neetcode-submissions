from typing import List


def find_max_in_each_list(nested_arr: List[List[int]]) -> List[int]:
    arr1 = []
    for sublist in nested_arr:
        max1 = 0 
        for x in sublist:
            if x>max1:
                max1 = x
        arr1.append(max1)
    return arr1

# do not modify below this line
print(find_max_in_each_list([[1, 2], [3, 4, 2]]))
print(find_max_in_each_list([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(find_max_in_each_list([[5, 6, 2, 8], [9], [9, 10], [11, 10, 11]]))
print(find_max_in_each_list([[10, 2, 3], [5, 1, 4], [2, 3]]))
