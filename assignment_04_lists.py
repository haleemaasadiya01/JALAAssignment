# Assignment 4: Lists (Arrays) in Python


def sum_of_elements(nums):
    total = 0
    for n in nums:
        total += n
    return total


def average(nums):
    if len(nums) == 0:
        return 0
    return sum_of_elements(nums) / len(nums)


def find_index(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1


def contains(nums, value):
    for n in nums:
        if n == value:
            return True
    return False


def remove_element(nums, value):
    if value in nums:
        nums.remove(value)
    return nums


def copy_list(source):
    dest = []
    for item in source:
        dest.append(item)
    return dest


def insert_at(nums, index, value):
    nums.insert(index, value)
    return nums


def min_and_max(nums):
    smallest = nums[0]
    largest = nums[0]
    for n in nums:
        if n < smallest:
            smallest = n
        if n > largest:
            largest = n
    return smallest, largest


def reverse_list(nums):
    result = []
    for i in range(len(nums) - 1, -1, -1):
        result.append(nums[i])
    return result


def find_duplicates(nums):
    duplicates = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j] and nums[i] not in duplicates:
                duplicates.append(nums[i])
    return duplicates


def count_even_odd(nums):
    even = 0
    odd = 0
    for n in nums:
        if n % 2 == 0:
            even += 1
        else:
            odd += 1
    return even, odd


def common_elements(a, b):
    result = []
    for x in a:
        if contains(b, x) and not contains(result, x):
            result.append(x)
    return result


def remove_duplicates(nums):
    result = []
    for n in nums:
        if not contains(result, n):
            result.append(n)
    return result


def second_largest(nums):
    unique = remove_duplicates(nums)
    if len(unique) < 2:
        return None
    first = second = None
    for n in unique:
        if first is None or n > first:
            second = first
            first = n
        elif second is None or n > second:
            second = n
    return second


def max_min_difference(nums):
    smallest, largest = min_and_max(nums)
    return largest - smallest


def has_12_and_23(nums):
    return contains(nums, 12) and contains(nums, 23)


def only_unique(nums):
    # keeps elements that appear exactly once
    result = []
    for n in nums:
        count = 0
        for m in nums:
            if m == n:
                count += 1
        if count == 1:
            result.append(n)
    return result


def frequency(nums):
    freq = {}
    for n in nums:
        freq[n] = freq.get(n, 0) + 1
    return freq


def sort_list(nums):
    # simple bubble sort, no sort() or sorted() used
    arr = copy_list(nums)
    for i in range(len(arr)):
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def merge_no_duplicates(a, b):
    merged = copy_list(a)
    for x in b:
        if not contains(merged, x):
            merged.append(x)
    return merged


if __name__ == "__main__":
    data = [4, 8, 15, 16, 23, 42, 8, 4]
    other = [15, 42, 7, 99]

    print("Sum:", sum_of_elements(data))
    print("Average:", average(data))
    print("Index of 16:", find_index(data, 16))
    print("Index of 100:", find_index(data, 100))
    print("Contains 23:", contains(data, 23))
    print("After removing 15:", remove_element(copy_list(data), 15))
    print("Copied list:", copy_list(data))
    print("After inserting 99 at index 2:", insert_at(copy_list(data), 2, 99))
    print("Min and max:", min_and_max(data))
    print("Reversed:", reverse_list(data))
    print("Duplicates:", find_duplicates(data))
    print("Even and odd count:", count_even_odd(data))
    print("Common elements:", common_elements(data, other))
    print("Without duplicates:", remove_duplicates(data))
    print("Second largest:", second_largest(data))
    print("Max minus min:", max_min_difference(data))
    print("Contains both 12 and 23:", has_12_and_23(data))
    print("Only unique elements:", only_unique(data))
    print("Frequency:", frequency(data))
    print("Sorted (no built-ins):", sort_list(data))
    print("Merged without duplicates:", merge_no_duplicates(data, other))
