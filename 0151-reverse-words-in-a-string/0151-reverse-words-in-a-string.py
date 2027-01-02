class Solution(object):
    def reverseWords(self, s):
         
        chars = list(s)
        n = len(chars)

        def reverse_range(arr, left, right):
            while left < right:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1

        reverse_range(chars, 0, n - 1)

        j = 0
        i = 0

        while i < n:

            if chars[i] == ' ':
                i += 1
                continue

            if j != 0:
                chars[j] = ' '
                j += 1

            start = j

            while i < n and chars[i] != ' ':
                chars[j] = chars[i]
                j += 1
                i += 1

            reverse_range(chars, start, j - 1)

        return ''.join(chars[:j])