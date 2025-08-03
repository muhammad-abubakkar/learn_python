def solution(value: list) -> list:
    if not value:
        return []
    
    count = 0
    sum = 0

    for x in value:
        if x > 0:
            count += 1
        elif x < 0:
            sum += x
            
    return [count, sum]


# Example usage:
if __name__ == "__main__":
    print(solution([1, 2, 3, 4, 5, 0, -1, -2, -3, -4, -5]))  # Expected output: [5, -15]