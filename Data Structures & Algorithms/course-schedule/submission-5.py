class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjancencyList = {k:[] for k in range(0,numCourses)}
        for a,b in prerequisites:
            adjancencyList[b].append(a)
        topological = []
        visited = set()
        currentpath = set()
        hasCycle = False
        def topologicalSort(node,adjancencyList,visited,currentpath,topo):
            nonlocal hasCycle 
            if node in currentpath:
                hasCycle=True
                return
            if node in visited:
                return 
            currentpath.add(node)
            visited.add(node)
            for nei in adjancencyList[node]:
                topologicalSort(nei,adjancencyList,visited,currentpath,topo)
            currentpath.remove(node)
            topo.append(node)
            return
        for i in range(numCourses):
            topologicalSort(i,adjancencyList,visited,currentpath,topological)
        return not hasCycle
        