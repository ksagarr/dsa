""" sliding window problems identification: 
    1) ququestions related to array or string
    2) if talk about array so ask about sub array or about string substring
    3) window size k 
"""
text = "aabaaabaa"
pattern = "aaba"

window_size = len(pattern)
frequency = {}

# Build frequency map of the pattern
for char in pattern:
    frequency[char] = frequency.get(char, 0) + 1

remaining = len(frequency)
left = 0
right = 0
answer = 0

while right < len(text):

    current_char = text[right]

    if current_char in frequency:
        frequency[current_char] -= 1
        if frequency[current_char] == 0:
            remaining -= 1

    current_window_size = right - left + 1

    if current_window_size < window_size:
        right += 1

    elif current_window_size == window_size:

        if remaining == 0:
            answer += 1

        left_char = text[left]

        if left_char in frequency:
            if frequency[left_char] == 0:
                remaining += 1
            frequency[left_char] += 1

        left += 1
        right += 1

print(answer)
