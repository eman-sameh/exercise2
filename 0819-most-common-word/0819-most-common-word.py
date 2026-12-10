from collections import Counter
class Solution(object):
    def mostCommonWord(self, paragraph, banned):
        for c in "!?',;.":
            paragraph = paragraph.replace(c, " ")

        paragraph = paragraph.lower().split(" ")

        counts = Counter(paragraph).most_common()

        for key, _ in counts:
            if (key not in banned) and (key != ""):
                return key
        