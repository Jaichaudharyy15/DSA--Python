# ==========================================================
# 2413. Smallest Even Multiple
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 0 ms (Beats 100%)
# Memory     : 12.4 MB (Beats 16%)
# Link       : https://leetcode.com/problems/smallest-even-multiple/
# ==========================================================

class Solution(object):
    def smallestEvenMultiple(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n % 2 == 0:
            return n
        return n*2
