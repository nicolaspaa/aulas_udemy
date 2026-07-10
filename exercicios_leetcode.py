
def lengthOfLastWord(s):
        #"   fly me   to   the moon  "
        #"  noom..."
    word_reversed = s[::-1]
    output_reversed = ''

    for i, char in enumerate(word_reversed):
        if i == 0:
            if char != ' ':
                output_reversed += char
                continue
            else:
                continue
            
        if char == ' 'and word_reversed[i - 1] == ' ':
            continue
        elif char != ' ':
            output_reversed += char
        if char == ' ' and word_reversed[i - 1] != ' ':
            break

    output = len(output_reversed)
    return output
            

s = "   fly me   to   the moon  "
print(lengthOfLastWord(s))
        

