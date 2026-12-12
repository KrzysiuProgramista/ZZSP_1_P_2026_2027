word = input("Type text: ").lower()
count_dict = {}

for c in word:
    if c >= "a" and c <= "z":
        if c not in count_dict:
            count_dict[c] = 1
        else:
            count_dict[c] += 1

for ch in sorted(count_dict):
    print(ch, ":", count_dict[ch])

top_char = ""
top_num = 0
for ch in count_dict:
    if count_dict[ch] > top_num:
        top_num = count_dict[ch]
        top_char = ch

print(top_char)
