from collections import deque
class Solution:
    def killProcess(self, pid: List[int], ppid: List[int], kill: int) -> List[int]:
        killed_processes = []
        adjancencyList = {}
        for child,parent in zip(pid,ppid):
            
            if parent not in adjancencyList:
                adjancencyList[parent] = [child]
            else:
                adjancencyList[parent].append(child) 
        queue = deque([kill])
        while(queue):
            length = len(queue)
            for _ in range(length):
                process = queue.popleft()
                killed_processes.append(process)
                child_processes = adjancencyList.get(process,[])
                queue.extend(child_processes)
        return killed_processes
        