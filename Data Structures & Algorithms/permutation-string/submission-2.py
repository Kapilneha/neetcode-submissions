class Solution:
    def checkInclusion(self, s1, s2):

        # Check whether s1 can fit inside s2
        if len(s1) > len(s2):
            return False

        left = 0
        k = len(s1)
        count1 = {}
        count2 = {}

        # Build frequency dictionary for s1
        for ch in s1:
            count1[ch] = count1.get(ch, 0) + 1

        for right in range(len(s2)):

            # ADD incoming character
            count2[s2[right]] = count2.get(s2[right], 0) + 1

            # CHECK window size
            if right - left + 1 == k:

                # Check whether frequencies match
                if count1 == count2:
                    return True

                # REMOVE outgoing character
                count2[s2[left]] -= 1

                # Delete key if frequency becomes zero
                if count2[s2[left]] == 0:
                    del count2[s2[left]]

                # MOVE left pointer
                left += 1

        return False