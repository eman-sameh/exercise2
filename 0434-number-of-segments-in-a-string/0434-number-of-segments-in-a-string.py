class Solution(object):
    def countSegments(self, s):
        return len([c for c in s.split(" ") if c])