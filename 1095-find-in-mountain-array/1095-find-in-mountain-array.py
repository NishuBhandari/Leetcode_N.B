class Solution:
    def findInMountainArray(self, target: int, mountain_arr: 'MountainArray') -> int:
        n = mountain_arr.length()
        cache = {}

        def get(i):
            if i not in cache:
                cache[i] = mountain_arr.get(i)
            return cache[i]

        left = 0
        right = n - 1

        while left < right:
            mid = (left + right) // 2

            if get(mid) < get(mid + 1):
                left = mid + 1
            else:
                right = mid

        peak = left

        def binary_search(left, right, increasing):
            while left <= right:
                mid = (left + right) // 2
                value = get(mid)

                if value == target:
                    return mid

                if (value < target) == increasing:
                    left = mid + 1
                else:
                    right = mid - 1

            return -1

        ans = binary_search(0, peak, True)

        if ans != -1:
            return ans

        return binary_search(peak + 1, n - 1, False)