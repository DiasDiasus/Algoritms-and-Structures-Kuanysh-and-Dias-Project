class SortingAlgorithms:
    """Класс с алгоритмами сортировки"""

    @staticmethod
    def bubble_sort(arr, key=None, reverse=False):
        """Bubble Sort"""
        n = len(arr)
        arr = arr.copy()

        for i in range(n):
            for j in range(0, n - i - 1):
                a = arr[j] if key is None else key(arr[j])
                b = arr[j + 1] if key is None else key(arr[j + 1])

                if (a < b) if reverse else (a > b):
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]

        return arr

    @staticmethod
    def insertion_sort(arr, key=None):
        """Insertion Sort"""
        arr = arr.copy()

        for i in range(1, len(arr)):
            key_item = arr[i]
            j = i - 1

            current_key = key(key_item) if key else key_item
            while j >= 0 and (key(arr[j]) if key else arr[j]) > current_key:
                arr[j + 1] = arr[j]
                j -= 1

            arr[j + 1] = key_item

        return arr


class SearchAlgorithms:
    """Класс с алгоритмами поиска"""

    @staticmethod
    def linear_search(arr, target, key=None):
        """Linear Search"""
        for item in arr:
            if key:
                if key(item) == target:
                    return item
            else:
                if item == target:
                    return item
        return None

    @staticmethod
    def binary_search(arr, target):
        """Binary Search (только для отсортированных массивов)"""
        low = 0
        high = len(arr) - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                low = mid + 1
            else:
                high = mid - 1

        return -1