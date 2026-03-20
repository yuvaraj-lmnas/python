class Solution:
    def thirdLargest(self,arr):
        if len(arr)<3:
            return -1
            
        else:
            arr.sort()
            output=arr[-3]
            return output