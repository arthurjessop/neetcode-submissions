class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        deduplicated = set(nums)
        return len(deduplicated) < len(nums)