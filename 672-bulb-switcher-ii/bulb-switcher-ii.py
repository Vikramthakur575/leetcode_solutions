
class Solution:
    def flipLights(self, n: int, presses: int) -> int:

        seen = set()

        # Check all 16 combinations
        for mask in range(16):

            # Count how many buttons are pressed odd times
            odd_count = bin(mask).count('1')

            # Check whether exactly 'presses' is possible
            if odd_count > presses:
                continue

            if (presses - odd_count) % 2 != 0:
                continue

            # Only first 6 bulbs are needed
            bulbs = []

            for i in range(1, min(n, 6) + 1):

                # Initially every bulb is ON
                state = 1

                # Button 1: All bulbs
                if mask & 1:
                    state ^= 1

                # Button 2: Even bulbs
                if mask & 2 and i % 2 == 0:
                    state ^= 1

                # Button 3: Odd bulbs
                if mask & 4 and i % 2 == 1:
                    state ^= 1

                # Button 4: Positions 1, 4, 7...
                if mask & 8 and (i - 1) % 3 == 0:
                    state ^= 1

                bulbs.append(state)

            # Store unique configurations
            seen.add(tuple(bulbs))

        return len(seen)
