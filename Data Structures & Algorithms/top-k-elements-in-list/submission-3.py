class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        my_List = []
        mySet = {}
        for n in nums:
            if n in mySet:
                mySet[n] += 1
            else:
                mySet[n] = 1
        while k > 0:
            my_List.append(max(mySet, key=mySet.get))
            mySet.pop(max(mySet, key=mySet.get))
            k -= 1
        return my_List