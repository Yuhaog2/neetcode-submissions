from typing import List, Tuple


def best_student(scores: List[Tuple[str, int]]) -> str:
    max_Score = 0
    max_Student = ""
    for x , y in scores:
        if (max_Score<y):
            max_Score = y
            max_Student = x
    return max_Student
        


# do not modify below this line
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 100)]))
print(best_student([("Alice", 90), ("Bob", 100), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 90), ("Charlie", 80), ("David", 100)]))
