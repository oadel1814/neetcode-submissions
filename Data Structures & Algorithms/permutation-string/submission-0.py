class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # return True if s2 contains a permutation of s1

        if len(s1) > len(s2):
            return False

        f1 = [0] * 26
        for c in s1:
            f1[ord(c) - ord('a')] += 1
        
        f2 = [0] * 26
        for i in range(len(s1)):
            f2[ord(s2[i]) - ord('a')] += 1

        if f1 == f2:
            return True

        print(f1, f2)

        for i in range(1, len(s2) - len(s1) + 1):
            f2[ord(s2[i - 1]) - ord('a')] -= 1
            f2[ord(s2[i + len(s1) - 1]) - ord('a')] += 1
            if f1 == f2:
                return True
        return False
            
            
