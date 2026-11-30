class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        dic = {}

       
        for i in range(0, len(arr)):
            if arr[i] in dic:
                dic[arr[i]] += 1
            else:
                dic[arr[i]] = 1

        
        seen = {}
        for count in dic.values():
            if count in seen:
                return False
            seen[count] = 1

        return True