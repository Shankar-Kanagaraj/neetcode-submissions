class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
            racecar

            r = 2
            a = 2
            c = 2
            e = 1

            carrace

            c = 2
            a = 2
            r = 2
            e = 1
        """ 

        s_counter = {};
        t_counter = {};

        for s_letter in s:
            if s_letter in s_counter:
                s_counter[s_letter] = s_counter[s_letter] + 1
            else:
                s_counter[s_letter] = 1

        for t_letter in t:
            if t_letter in t_counter:
                t_counter[t_letter] = t_counter[t_letter] + 1
            else:
                t_counter[t_letter] = 1

        return s_counter == t_counter

