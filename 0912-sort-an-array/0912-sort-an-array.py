class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        def mergeSort(arr, st, end):
            if st == end:
                return arr
            mid = (st + end)//2
            mergeSort(arr, st, mid)
            mergeSort(arr, mid + 1, end)

            merge(arr, st, mid, end)

            return arr

        def merge(arr, st, mid, end):
            left, right = arr[st:mid + 1], arr[mid + 1:end + 1]
            i,j,k = 0,0,st

            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    arr[k] = left[i]
                    i += 1

                else:
                    arr[k] = right[j]
                    j += 1

                k += 1
            
            while i < len(left):
                arr[k] = left[i]
                k += 1
                i += 1

            while j < len(right):
                arr[k] = right[j]
                k += 1
                j += 1

        return mergeSort(nums, 0, len(nums) - 1)