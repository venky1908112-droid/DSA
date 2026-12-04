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

        def dfs(key, gp):
            if gid[key] != 0:
                return 
            gid[key] = gp
            for v in d[key]:
                dfs(v, gp)
            
        for key in d.keys():
            if gid[key] != 0:
                continue
            dfs(key, group)
            group += 1
        
        groups = defaultdict(set)
        for i in range(n):
            if gid[i] == 0:
                continue
            groups[gid[i]].add(i)
        res = [""] * n

        def solve(one_gp):
            nw = sorted(list(one_gp))
            temp = []
            for v in one_gp:
                temp.append(s[v])
            temp.sort()
            for t,i in zip(temp, nw):
                res[i] = t

        for val in groups.values():
            solve(val)
        
        for i in range(n):
            if res[i] == "":
                res[i] = s[i]
        return ''.join(res)