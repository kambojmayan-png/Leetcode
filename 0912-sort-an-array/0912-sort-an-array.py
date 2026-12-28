class Solution(object):
    def merge(self, st, end, arr):
        ARR = []
        mid = (st + end)//2 
        i,j = st,mid+1
        while i <= mid and j <= end:
            if arr[i] < arr[j]:
                ARR.append(arr[i])
                i += 1
            else:
                ARR.append(arr[j])
                j += 1

        ARR.extend(arr[i:mid + 1])
        ARR.extend(arr[j:end + 1])

        arr[st:end+1] = ARR

    def mergeSort(self, st, end, arr):
        if st>=end:
            return

        mid = (st - end)//2 + end

        self.mergeSort(st, mid, arr)
        self.mergeSort(mid+1, end, arr)

        self.merge(st, end, arr)

    def sortArray(self, nums):

        self.mergeSort(0, len(nums) - 1, nums)

        return nums