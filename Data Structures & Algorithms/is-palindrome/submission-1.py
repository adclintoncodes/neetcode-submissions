class Solution:
    def isPalindrome(self, s: str) -> bool:
        

        #plan:
        #implement using two pointers
        #check if the value at the left pointer is equal to the right pointer
        #if not equal return fals immediately
        #keep looping through the string by decreasing the right pointer and increasing the left poitner both by 1 
        #exit the while loop if the right poitner is equal to the right pointer.
        #return True after the while loop is done


        #edge cases:
        #ignore all non-alpha strings

        #Implement
        #eliminate all non_alpha-numeric characters
        string_list = []
        for i in range(len(s)):
            if s[i].isalnum():
                string_list.append(s[i].lower())
        #initiate two pointers right and left
        n = len(string_list)
        left  = 0
        right = n - 1

        while left < right:
            if string_list[left] != string_list[right]:
                return False
            right -= 1
            left += 1
        return True