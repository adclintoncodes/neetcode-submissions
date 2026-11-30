class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        
        #create a bucket of length len(nums)
        bucket = []
        for _ in range(len(nums) + 1):
            bucket.append([])
        
        #populate bucket.
        for num, count in freq.items():
            bucket[count].append(num)
        
        #return the top-k most frequent elements
        n = len(bucket)
        res = []
        for i in range(n-1, 0, -1):
            sub_bucket = bucket[i]
            for j in range(len(sub_bucket)):
                res.append(sub_bucket[j])
                if len(res) == k:
                    return res


 
        
                 
    
        