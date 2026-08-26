#   Sliding Window use finding maximum subarray when the windows are given.

numbers = [3,8,2,5,7,6,12]
window = 4
current = 0
for i in range(0,window):
    current += numbers[i]
maxx = current
for i in range(window , len(numbers)):
    current = current-numbers[i-window] + numbers[i]
    if current > maxx:
        maxx = current
print(maxx)