class Solution:
    def calculate(self, s: str) -> int:
        result = 0 
        stack = []
        s = s.replace(" ","")
        s+="+"
        prev_op = ""
        idx = 0 
        while(idx<len(s)):
            char = s[idx]
            if char.isnumeric():
                result = result*10+int(char)
            else:
                if char=="(":
                    bracket_count=1
                    for i in range(idx+1,len(s)):
                        if s[i]=="(":
                            bracket_count+=1
                        elif s[i]==")":
                            bracket_count-=1
                            if bracket_count==0:
                                break
                    substring_to_recursively_evaluate = s[idx+1:i]
                    result = self.calculate(substring_to_recursively_evaluate)
                    idx=i+1
                    continue
                if prev_op=="/":
                    last_number = stack.pop()
                    result = int(last_number/result)
                elif prev_op=="*":
                    last_number = stack.pop()
                    result = last_number*result
                elif prev_op=="-":
                    result = -result
                stack.append(result)
                result=0
                prev_op=char
            idx+=1
        return sum(stack)