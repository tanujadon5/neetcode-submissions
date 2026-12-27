class Solution:
    def isValid(self, s: str) -> bool:
        hash = {')':'(',']':'[','}':'{'}
        stack = []
        
        for i in range(len(s)):
            ## to push only opening char in stack
            if(s[i] not in hash): 
                stack.append(s[i])
            ## if closing bracket
            else : 
                # if more closing char than opening
                if not stack:
                    return False
                # non matching char
                if(stack[-1] == hash[s[i]]):
                    stack.pop()
                else:
                    return False
        
        return True if not stack else False
            
        
            


            


