class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        #plan
        #we can use bucket sort together with a hash-map

        #create a hashmap keeping track of frequency
        freq = {}

        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1


        count = {}

        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        #create a bucket of length nums + 1
        bucket = []
        for i in range(len(nums) + 1):
            bucket.append([])
        
        #append the list of all nums with same frequency at the index in bucket whihc is equivalent to their frequncy

        for n, c in count.items():
            bucket[c].append(n)

        #loop through the bucket backwards and return the list of the k most frequent elements
        res = []
        for i in range(len(bucket)-1, 0, -1):
            sub_bucket = bucket[i]
            for j in range(len(sub_bucket)):
                res.append(sub_bucket[j])
                if len(res) == k:
                    return res


    
        