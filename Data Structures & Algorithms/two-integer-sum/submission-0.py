class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 1. Create an empty hash map (dictionary) to store {number: index}
        seen = {}
        
        # 2. Iterate through the list once with index 'i'
        for i in range(len(nums)):
            # 3. Calculate the missing number needed to hit target
            difference = target - nums[i]
            
            # 4. Check if that missing number is already in our hash map
            if difference in seen:
                # Found it! Return the saved index and current index
                return [seen[difference], i]
                
            # 5. Otherwise, store the current number and its index, then move on
            seen[nums[i]] = i

        
        
            

        