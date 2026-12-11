class Solution(object):
    def myAtoi(self, s):
        if (not s) or s[0] not in " +-0123456789":
            return 0

        s = s.strip()

        num = 0
        if s.startswith("-") or s.startswith("+"):
            for c in s[1:]:
                if c in "0123456789":
                    num = (num * 10) + (ord(c) % 48)
                else:
                    break
        else:
            for c in s:
                if c in "0123456789":
                    num = (num * 10) + (ord(c) % 48)
                else:
                    break

        if s.startswith("-"):
            return max(-num, (-2 ** 31))

        else:
            return min(num, ((2 ** 31) - 1))