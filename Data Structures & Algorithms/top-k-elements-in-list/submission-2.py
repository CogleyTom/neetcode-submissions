class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        myList = []
        myMap = {}
        for n in nums:
            if n in myMap:
                myMap[n] += 1
            else:
                myMap[n] = 1
        while k > 0:
            max_key = max(myMap, key = myMap.get)
            myList.append(max_key)
            myMap.pop(max_key)
            k -= 1
        return myList