import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        final_stone = None
        if len(stones) == 0:
            return final_stone
        elif len(stones) == 1:
            final_stone = stones[0]
        else:    
            # max_heap
            negative_stones = [-i for i in stones]
            heapq.heapify(negative_stones)
            
            while(len(negative_stones) > 1):
                heaviest = -1 * heapq.heappop(negative_stones)
                second_heaviest = -1 * heapq.heappop(negative_stones)

                remaining = heaviest - second_heaviest

                if remaining != 0:
                    heapq.heappush(negative_stones, -1 * remaining)
            
            if len(negative_stones):
                final_stone = -1 * negative_stones[0]
            else:
                final_stone = 0
            
        
        return final_stone
