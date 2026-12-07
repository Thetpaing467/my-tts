import re

# အခြေခံ ဗျည်းနှင့် သရ အသံထွက်ပြောင်းလဲမှုဇယား
CONSONANTS = {
    'က': 'k', 'ခ': 'kh', 'ဂ': 'g', 'ဃ': 'g', 'င': 'ng',
    'စ': 's', 'ဆ': 'hs', 'ဇ': 'z', 'ဈ': 'z', 'ည': 'ny', 'ဉ': 'ny',
    'ဋ': 't', 'ဌ': 'ht', 'ဍ': 'd', 'ဎ': 'd', 'ဏ': 'n',
    'တ': 't', 'ထ': 'ht', 'ဒ': 'd', 'ဓ': 'd', 'န': 'n',
    'ပ': 'p', 'ဖ': 'hp', 'ဗ': 'b', 'ဘ': 'b', 'မ': 'm',
    'ယ': 'y', 'ရ': 'y', 'လ': 'l', 'ဝ': 'w', 'သ': 'th',
    'ဟ': 'h', 'ဠ': 'l', 'အ': 'a'
}

MEDIALS = {
    'ျ': 'y', 'ြ': 'y', 'ွ': 'w', 'ှ': 'h'
}

VOWELS = {
    'ာ': 'ar', 'ါ': 'ar', 'ိ': 'i', 'ီ': 'ee', 'ု': 'u', 'ူ': 'oo',
    'ေ': 'ay', 'ဲ': 'el', 'ော': 'aw', 'ေါ': 'aw', 'ို': 'o', 'ံ': 'an'
}

FINALS = {
    'က်': 'et', 'င်': 'in', 'စ်': 'it', 'ည်': 'ee', 'ဉ်': 'in',
    'တ်': 'at', 'န်': 'an', 'ပ်': 'at', 'မ်': 'an', 'ယ်': 'el'
}

def burmese_to_phoneme(text):
    # ပုဒ်ဖြတ်များကို နေရာလွတ်ပြောင်းခြင်း
    text = text.replace('။', ' . ').replace('၊', ' , ')
    
    # စကားလုံးတစ်လုံးချင်းစီကို အသံထွက်ပြောင်းရန် (အခြေခံစနစ်)
    result = []
    words = text.split()
    
    for word in words:
        converted = ""
        i = 0
        while i < len(word):
            # အသတ်ပါသော စကားလုံးတွဲများ စစ်ဆေးခြင်း
            if i + 1 < len(word) and word[i:i+2] in FINALS:
                converted += FINALS[word[i:i+2]]
                i += 2
                continue
            
            char = word[i]
            if char in CONSONANTS:
                converted += CONSONANTS[char]
            elif char in MEDIALS:
                converted += MEDIALS[char]
            elif char in VOWELS:
                converted += VOWELS[char]
            elif char in ['့', 'း', '်']:
                pass # အသံအနိမ့်အမြင့် သင်္ကေတများ ချန်လှပ်ခြင်း
            else:
                converted += char
            i += 1
        result.append(converted)
        
    return " ".join(result)

if __name__ == "__main__":
    sample = "မင်္ဂလာပါ ခင်ဗျာ။"
    print(burmese_to_phoneme(sample))
