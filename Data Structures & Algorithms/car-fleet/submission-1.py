class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        pairs = list(zip(position, speed))
        pairs.sort(reverse=True)

        for pos, spd in pairs:
            arrival_time = (target - pos)/spd
            if (not stack or arrival_time > stack[-1]):
                stack.append(arrival_time)

        return len(stack)
        