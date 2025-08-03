def minimum(nums: list) -> int:
    min = nums[0]
    
    for x in nums:
        min = x if x < min else min

    return min


def maximum(nums: list) -> int:
    max = nums[0]

    for x in nums:
        max = x if x > max else max

    return max

# Example usage:
if __name__ == "__main__":
    print(minimum([15, -25, 70, 5]))  # Expected output: -25
    print(maximum([1, 2, 3, 4, 5, 0, -1, -2, -3, -4, -5]))  # Expected output: 5