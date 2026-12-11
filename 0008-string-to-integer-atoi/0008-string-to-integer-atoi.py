class Solution(object):
    def myAtoi(self, s):
        s = s.lstrip()

        if not s:
            return 0

        sign = -1 if s[0] == "-" else 1
        if s[0] in "+-":
            s = s[1:]

        num = 0
        for c in s:
            if c.isdigit():
                num = (num * 10) + (ord(c) % 48)
            else:
                break

        num *= sign
        return max(-2**31, min(num, 2**31 - 1))