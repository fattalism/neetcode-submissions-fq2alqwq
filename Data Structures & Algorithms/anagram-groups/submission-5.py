class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # hasmap that stores ascii of word as key
        # append the list of words that matches the key

        hashmap: dict[str,List] = {}

        for st in strs:
            key = "".join(sorted(st))
            if hashmap.get(key) is None:
                hashmap[key] = []
            hashmap[key].append(st)
        
        
        return [value for key,value in hashmap.items()]
        