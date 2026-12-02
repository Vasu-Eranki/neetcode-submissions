class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        results = [0]*len(temperatures)
        for i in range(len(temperatures)-1,-1,-1):
            todays_temperature = temperatures[i]

            while(stack and todays_temperature>=stack[-1][0]):
                stack.pop()
            if stack:
                results[i]=stack[-1][1]-i
            stack.append((todays_temperature,i))
        return results
        