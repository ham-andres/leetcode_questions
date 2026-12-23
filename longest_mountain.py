'''
You may recall that an array arr is a mountain array if and only if:

arr.length >= 3
There exists some index i (0-indexed) with 0 < i < arr.length - 1 such that:
arr[0] < arr[1] < ... < arr[i - 1] < arr[i]
arr[i] > arr[i + 1] > ... > arr[arr.length - 1]
Given an integer array arr, return the length of the longest subarray, which is a mountain. Return 0 if there is no mountain subarray.

 

Example 1:

Input: arr = [2,1,4,7,3,2,5]
Output: 5
Explanation: The largest mountain is [1,4,7,3,2] which has length 5.
Example 2:

Input: arr = [2,2,2]
Output: 0
Explanation: There is no mountain.
'''


class Solution:
    def longestMountain(self, arr: list[int]) -> int:
        n = len(arr)
        
        res = up = down = 0
        # if(n < 3):
        #     return 0
        for i in range(1, n):
            if arr[i] > arr[i-1]:
                if down > 0:
                    up = down = 0
                up += 1
            elif arr[i] < arr[i-1]:
                down += 1
            else:
                up = down = 0
            if up > 0 and down > 0:
                res = max(res, up + down + 1)
        return res

'''
complete this
dry run: 
i    |   down   |  up  |  res  |
1 (1)       1        0      0      // for check if arr[i] < arr[i-1]
2 (4)       0        0      0
'''
