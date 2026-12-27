class Solution:
    def isValid(self, s: str) -> bool:

        cltoop = { '}': '{', ']' : '[', ')' : '('}
        st = []

        for i in s:

            if i in cltoop:
                #stack should not be empty and always have a openining bracket
                if st and st[-1] == cltoop[i]:
                    st.pop()

                else:
                    return False

            else:
                st.append(i)


        return True if not st else False
        