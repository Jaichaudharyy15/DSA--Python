# ==========================================================
# 2469. Convert the Temperature
# Difficulty : Easy
# Language   : Python
# Solution   : #1
# Runtime    : 1 ms (Beats 4%)
# Memory     : 12.4 MB (Beats 17%)
# Link       : https://leetcode.com/problems/convert-the-temperature/
# ==========================================================

class Solution(object):
    def convertTemperature(self, celsius):
        """
        :type celsius: float
        :rtype: List[float]
        """
        fahrenheit = celsius * 1.8 + 32
        kelvin = celsius + 273.15
        return[kelvin, fahrenheit]
        