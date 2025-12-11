from typing import Tuple, List, Union

def binary_search_upper_bound(
    arr: List[Union[int, float]], 
    target: Union[int, float]
) -> Tuple[int, int]:
    
    n = len(arr)
    # Змінна для відстеження індексу верхньої межі. 
    # За замовчуванням це n, що означає "всі елементи менші".
    upper_bound_index = n 
    
    left = 0
    right = n - 1
    iterations = 0

    while left <= right:
        iterations += 1
        mid = left + (right - left) // 2  # Уникнення переповнення
        
        if arr[mid] >= target:
            upper_bound_index = mid
            right = mid - 1
        else:
            left = mid + 1
            
    return iterations, upper_bound_index

# Приклади використання 
print("--- Приклад 1: Звичайний пошук ---")
# Відсортований масив з дробовими числами
data1 = [1.5, 2.0, 3.1, 4.5, 4.5, 6.0, 7.2] 
target1 = 4.5

iterations1, upper_bound1 = binary_search_upper_bound(data1, target1)
print(f"Масив: {data1}")
print(f"Цільове значення: {target1}")
print(f"Ітерацій: {iterations1}")
print(f"Індекс верхньої межі (перше 4.5): {upper_bound1}") 

print("\n--- Приклад 2: Цільове значення відсутнє ---")
data2 = [10.1, 20.3, 30.5, 40.7, 50.9]
target2 = 25.0

iterations2, upper_bound2 = binary_search_upper_bound(data2, target2)
print(f"Масив: {data2}")
print(f"Цільове значення: {target2}")
print(f"Ітерацій: {iterations2}")
print(f"Індекс верхньої межі (перше 30.5): {upper_bound2}") 

print("\n--- Приклад 3: Цільове значення менше за всі елементи ---")
data3 = [100.0, 101.1, 102.2]
target3 = 50.0

iterations3, upper_bound3 = binary_search_upper_bound(data3, target3)
print(f"Масив: {data3}")
print(f"Цільове значення: {target3}")
print(f"Ітерацій: {iterations3}")
print(f"Індекс верхньої межі (перше 100.0): {upper_bound3}") 

print("\n--- Приклад 4: Цільове значення більше за всі елементи ---")
data4 = [1.0, 2.0, 3.0]
target4 = 5.0

iterations4, upper_bound4 = binary_search_upper_bound(data4, target4)
print(f"Масив: {data4}")
print(f"Цільове значення: {target4}")
print(f"Ітерацій: {iterations4}")
print(f"Індекс верхньої межі: {upper_bound4}") 

