class Solution:
    def romanToInt(self, s: str) -> int:
        dic = {
                "I" : 1,
                "V" : 5,
                "X" : 10,
                "L" : 50,
                "C" : 100,
                "D" : 500,
                "M" : 1000
            }

        num = 0
        out_of_range_flag = False

        for i in range(0, len(s)):
            if i > (len(s) - 2):
                out_of_range_flag = True

            if not out_of_range_flag and s[i] == "I" and (s[i+1] == "V" or s[i+1] == "X"):
                num -= dic[s[i]]
            elif not out_of_range_flag and s[i] == "X" and (s[i+1] == "L" or s[i+1] == "C"):
                num -= dic[s[i]]
            elif not out_of_range_flag and s[i] == "C" and (s[i+1] == "M" or s[i+1] == "D"):
                num -= dic[s[i]]
            else:
                num += dic[s[i]]

        return num