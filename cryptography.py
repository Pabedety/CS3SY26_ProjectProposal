#import statements


#universal lists
capital_letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
undercase_letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
digits = [1,2,3,4,5,6,7,8,9,0]
#actual functions 
def baseplate():
    #status: [incomplete, buggy, complete, verified]
        #incomplete = not finished
        #buggy = finished but has been verified to have bugs
        #complete = finished and has not been verified to not have bugs
        #verified = finished and has been verified to not have bugs.
    #credit: [who made the function]
    #description: [description of function]
    return "this is not supposed to be used"


def caesar(string, shift):
    #status: Verified
    #credit: Kerrwin Chua (Pabedety)
    #description: shift all recognized characters by the same shift, looping around if needed. Unsupported characters will stay constant.
    listed_string = list(string)
    for i in listed_string:
        if i in capital_letters:
            index = capital_letters.index(i)
            new_index = (index + shift) % 26
            listed_string[listed_string.index(i)] = capital_letters[new_index]
        elif i in undercase_letters:
            index = undercase_letters.index(i)
            new_index = (index + shift) % 26
            listed_string[listed_string.index(i)] = undercase_letters[new_index]
        elif i in digits:
            index = digits.index(int(i))
            new_index = (index + shift) % 10
            listed_string[listed_string.index(i)] = str(digits[new_index])
        else:
            listed_string[listed_string.index(i)] = i
            #unsupported characters will stay constant
    finish = "".join(listed_string) #turns it back into a string
    return finish

def vigenere(string, key):
    #status: Complete
    #credit: Kerrwin Chua (Pabedety)
    #description: like caesar cipher but the shift for each character will change. If key = 123, then first char is shifted by 1, 2nd char shifted by 2, etc. if 2nd char was unrecognized, 3rd char shift by 3 still
    listed_string = list(string)
    listed_key = list(key)
    key_index = 0
    for i in listed_string:
        if i in capital_letters:
            index = capital_letters.index(i)
            shift = int(listed_key[key_index % len(listed_key)])
            new_index = (index + shift) % 26
            listed_string[listed_string.index(i)] = capital_letters[new_index]
        elif i in undercase_letters:
            index = undercase_letters.index(i)
            shift = int(listed_key[key_index % len(listed_key)])
            new_index = (index + shift) % 26
            listed_string[listed_string.index(i)] = undercase_letters[new_index]
        elif i in digits:
            index = digits.index(int(i))
            shift = int(listed_key[key_index % len(listed_key)])
            new_index = (index + shift) % 10
            listed_string[listed_string.index(i)] = str(digits[new_index])
        else:
            listed_string[listed_string.index(i)] = i
            #unsupported characters will stay constant
        print(f"Current character(uncrypted): {i}, shift: {shift}")
        key_index += 1
        key_index = key_index % len(listed_key)

    finish = "".join(listed_string)
    return finish



#testing
"""
test_string = "Hello World!"
test_key = "123"
print(vigenere(test_string, test_key))
"""
#wrap in triple quotations if not using.
