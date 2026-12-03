class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        results = []
        adjancencyList = {}
        for account in accounts:
            emails = account[1:]
            for i in range(0,len(emails)):
                for j in range(i+1,len(emails)):
                    email_i = emails[i]
                    email_j = emails[j]
                    if email_i not in adjancencyList:
                        adjancencyList[email_i]=[]
                    if email_j not in adjancencyList:
                        adjancencyList[email_j]=[]
                    adjancencyList[email_i].append(email_j)
                    adjancencyList[email_j].append(email_i)
        results =[]
        visited = set()
        for account in accounts:
            name, emails = account[0],account[1:]
            all_emails_for_this_name = []
            if emails[0] in visited:
                continue
            queue =[emails[0]]
            visited.add(emails[0])
            while(queue):
                length = len(queue)
                for _ in range(length):
                    email = queue.pop()
                    all_emails_for_this_name.append(email)
                    known_emails_connected_to_this = adjancencyList.get(email,[])
                    for next_email_to_check in known_emails_connected_to_this:
                        if next_email_to_check not in visited:
                            queue.append(next_email_to_check)
                            visited.add(next_email_to_check)
            all_emails_for_this_name.sort()
            results.append([name]+all_emails_for_this_name)
        return results


        
