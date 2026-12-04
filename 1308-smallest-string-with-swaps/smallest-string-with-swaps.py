from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        d = defaultdict(set)

        for x, y in pairs:
            d[x].add(y)
            d[y].add(x)

        gid = [0] * n
        group = 1

        def dfs(node, gp):
            if gid[node] != 0:
                return

            gid[node] = gp

            for v in d[node]:
                dfs(v, gp)

        for node in d:
            if gid[node] == 0:
                dfs(node, group)
                group += 1

        groups = defaultdict(list)

        for i in range(n):
            if gid[i] != 0:
                groups[gid[i]].append(i)

        res = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            indices.sort()

            for i, ch in zip(indices, chars):
                res[i] = ch

        return ''.join(res)