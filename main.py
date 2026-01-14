from typing import List


def is_even(num: int) -> bool:
    '''
    Определяет четность числа
    '''
    return num % 2 == 0


def get_avg(nums: List[int]) -> float:
    if not nums:
        return 0
    summa = 0
    for num in nums:
        summa += num
    count = len(nums)
    return summa / count

def add(a: int, b: int) -> int:
    return a+b

def get_perimetr(a,b):
    if a > 0 and b > 0:
        return (a+b) * 2
    raise ValueError('Длина сторон должна быть положительной')