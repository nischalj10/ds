class Solution:

    def encode(self, strs: List[str]) -> str:
        # add a "secret keyword" len of each str represented as numbers  
        # "secret keyword" and then just concatenate

        encoded_str = "😀"

        for string in strs:
            encoded_str = encoded_str + string + "😀"
        
        print(encoded_str)

        return encoded_str



    def decode(self, s: str) -> List[str]:
        delimiter = "😀"
        final_list = []

        for i in range(len(s)):
            if i == 0:
                # start of the first word 
                current_word = ""
                continue
            elif s[i] != delimiter:
                current_word += s[i]
                continue
            elif s[i] == delimiter:
                final_list.append(current_word)
                current_word = ""
                continue
            elif i == len(s)-1 :
                # end of string
                break
        
        return final_list
            




