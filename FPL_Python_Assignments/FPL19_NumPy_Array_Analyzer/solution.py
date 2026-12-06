import numpy as np

def analyze_array(numbers):
    arr = np.array(numbers)

    print("Maximum:", np.max(arr))
    print("Minimum:", np.min(arr))
    print("Mean: {:.2f}".format(np.mean(arr)))
    print("Elements at indices 1, 3, 5, ...:", arr[1::2])
    print("Array after adding 5:", arr + 5)


n = int(input())
numbers = list(map(int, input().split()))

analyze_array(numbers)
