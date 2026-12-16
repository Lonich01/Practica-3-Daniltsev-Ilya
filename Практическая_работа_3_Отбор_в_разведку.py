from functools import lru_cache


@lru_cache(maxsize=None)
def groups(n):
    if n < 3:
        return 0
    if n == 3:
        return 1
    odd = (n + 1) // 2
    even = n // 2
    return groups(odd) + groups(even)


def read_line(prompt):
    print(prompt)
    try:
        return input()
    except EOFError:
        return ""


def main():
    line = read_line("Введите количество солдат N:")
    if not line.strip():
        return
    n = int(line)
    print("Ответ:")
    print(groups(n))


if __name__ == "__main__":
    main()
