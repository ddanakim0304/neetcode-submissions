class Solution:
    def isPalindrome(self, s: str) -> bool:
        # start with each end of the string (i = 0, j = end of the string index)
        # increment , decrement by 1 and compare str[i], str[j].
        # if they are not the same, return False
        # if they are the same untill they are in the same index or until i > j, then return True

        s_modified = ""
        for i in s:
            if i.isalnum():
                s_modified += i.lower()
        print(s_modified)

        i = 0
        j = len(s_modified) - 1

        while i <= j:
            if s_modified[i] == s_modified[j]:
                i += 1
                j -= 1
            else:
                return False
        return True