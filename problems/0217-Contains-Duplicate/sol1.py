# ==========================================================
# 217. Contains Duplicate
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 20 ms (Beats 94%)
# Memory     : 25.8 MB (Beats 64%)
# Link       : https://leetcode.com/problems/contains-duplicate/
# ==========================================================

class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        return len(set(nums)) < len(nums)