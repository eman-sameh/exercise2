class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []

        def dfs(index, current, remaining):
            if remaining == 0:
                result.append(current.copy())
                return

            if remaining < 0 or index >= len(candidates):
                return

            current.append(candidates[index])
            dfs(index, current, remaining - candidates[index])

            current.pop()

            dfs(index + 1, current, remaining)

        dfs(0, [], target)
        return result