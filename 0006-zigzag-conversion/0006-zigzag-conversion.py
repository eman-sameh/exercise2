class Solution(object):
    def convert(self, s, numRows):
        # لو صف واحد أو عدد الصفوف أكبر من أو يساوي طول النص، الشكل مش هيتغير
        if numRows == 1 or numRows >= len(s):
            return s

        # مصفوفة لتخزين حروف كل صف لوحده
        rows = [''] * numRows
        current_row = 0
        going_down = False

        for char in s:
            rows[current_row] += char
            
            # نعكس الاتجاه لما نوصل لأول صف (0) أو آخر صف (numRows - 1)
            if current_row == 0 or current_row == numRows - 1:
                going_down = not going_down
            
            # نتحرك صف لتحت أو صف لفوق حسب الاتجاه
            current_row += 1 if going_down else -1

        # ندمج كل الصفوف في سترينج واحد
        return "".join(rows)