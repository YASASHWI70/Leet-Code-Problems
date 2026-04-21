class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                x = nums[i] + nums[j]
                if  x == target:
                    return []

'''pattern used "Pair Traversal Pattern"
This solution is called brute force. meaning: Try all possibilities, No optimization yet
1. Arrays
    Traversing arrays
    Access using index
2. Looping Techniques
    Single loop
    Nested loops
Controlling loop range (i + 1 trick)
3. Brute Force Thinking
    First step in problem solving
    Always start here in interviews
4. Problem-Solving Pattern
    This belongs to:
    Pair / Combination Problems
5. Optimization Path (VERY IMPORTANT)
    This problem teaches you:
    Brute Force → Optimization → Best Solution
Here:
    Brute force → O(n²)
    Optimized (hashmap) → O(n)'''