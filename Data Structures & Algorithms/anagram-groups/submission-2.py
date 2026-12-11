class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # the problem boils down to sorting each string and then       
        # hashing it and then storing the indexes

        sorted_strs = ["".join(sorted(strs[i])) for i in range(len(strs))]

        hash_map = {}
        final_list = []

        # create a hash map with key as the sorted string, and indices as values 
        for i in range(len(sorted_strs)):
            key = hash(sorted_strs[i])
            if key in hash_map:
                hash_map[key].append(i)
            else :
                hash_map[key] = [i]


        for key in hash_map:
            entry = []
            index_list = hash_map[key]
            for index in index_list:
                entry.append(strs[index])
            final_list.append(entry)

        return final_list






        
        

        