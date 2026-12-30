import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # eating rate
        # absolute min -> sum(piles[i])/ h
        # check if at that k -> will we satisfy the contraint in h hours

        # assume k. sum (math.ceil(piles[i]/k) )  = h

        # piles per h - max 1
        # piles per h (min) -  max pile/k

        # upperbound : max(piles) coz h >= len(piles)

        # check evevry option from upper bound going down.
        # last option that fit constraints is the answer

        # what is the cost of checking each option?
        # if we sort piles - we can know the number of piles that can be done in 1 H
        # very quickly and then will have a few that can't be

        
        # min_k = math.ceil(sum(piles) / h)
        min_k = 1
        max_k = max(piles)
        k_vals = [k for k in range(min_k, max_k+1)]

        # condition if k satisfes = sum(math.ceil(piles[i]/k) <= h)
        def satisfy(k):
            # print(f"checking {k}")
            t = 0
            for pile in piles:
                t += math.ceil(pile/k)
            return t <= h
        
        # find k that works - using binary tree

        l = 0
        r = len(k_vals) - 1
        possible = []

        while(l<=r):
            mid = (l+r)//2
            if satisfy(k_vals[mid]):
                # satisfies
                r = mid - 1
                possible.append(k_vals[mid])
                continue
            else:
                l = mid + 1
                continue

        # print(possible)

        return min(possible)

    






        