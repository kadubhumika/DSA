from collections import Counter


def check_palindrome(substring: str) -> bool:
    counts = Counter(substring)
    odd_count = sum(1 for freq in counts.values() if freq % 2 != 0)
    if len(substring) % 2 != 0:
        return odd_count == 1
    else:
        return odd_count == 0


def candies() -> None:
    name = input().strip()
    T = int(input())
    results = []
    for _ in range(T):
        k = int(input())
        total_cost = -1

        for i in range(len(name) - k + 1):
            substring = name[i: i + k]
            if check_palindrome(substring):
                total_cost = len(substring)
                break

        print(total_cost)


candies()




