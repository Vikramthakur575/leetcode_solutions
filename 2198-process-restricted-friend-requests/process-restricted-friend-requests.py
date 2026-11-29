
class Solution:
    def friendRequests(self, n, restrictions, requests):

        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX == rootY:
                return

            if rank[rootX] < rank[rootY]:
                parent[rootX] = rootY
            elif rank[rootX] > rank[rootY]:
                parent[rootY] = rootX
            else:
                parent[rootY] = rootX
                rank[rootX] += 1

        result = []

        for u, v in requests:

            rootU = find(u)
            rootV = find(v)

            # Already in the same friend group
            if rootU == rootV:
                result.append(True)
                continue

            can_be_friends = True

            # Check all restrictions
            for x, y in restrictions:
                rootX = find(x)
                rootY = find(y)

                if ((rootX == rootU and rootY == rootV) or
                    (rootX == rootV and rootY == rootU)):

                    can_be_friends = False
                    break

            if can_be_friends:
                union(rootU, rootV)
                result.append(True)
            else:
                result.append(False)

        return result

        