import re
from typing import Callable

def generator_numbers(text: str):
    for m in re.finditer(r" (\d+\.\d+) ", text):
        yield float(m.group(1))

def sum_profit(text: str, func: Callable):
    total = 0
    for num in func(text):
        total += num
    return total