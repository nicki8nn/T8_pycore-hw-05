import re
from typing import Callable, Generator

def generator_numbers(text: str):
    pattern = r'\b\d+(?:\.\d+)?\b'

    for match in re.finditer(pattern, text):
        yield float(match.group())

def sum_profit(text: str, func: Callable):
    return sum(func(text))

if __name__ == "__main__":
    import doctest
    doctest.testmod()

text = (
     "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
        )

total_income = sum_profit(text, generator_numbers)
print(total_income)