lst = [1,4, 8, 15, 17, 20, 451, 548]
sorted_lst = sorted(lst)

low=0
high=len(sorted_lst)-1

print("Hi I'm BST not BTS , B S T created by Aamir")
print('\nI guess the number which you think in your mind')
print("\nBut I need your help by answering just Yes or No for my questions\n")

while low<=high:
    mid = (low+high)//2
    print(f'Is it {sorted_lst[mid]}')

    yN = input('y/n : ')
    if yN.lower()=='y':
        break

    print("is it lower (y/n) : ",end='')
    lH = input()

    if lH.lower() == 'y':
        high=mid-1
    else:
        low=mid+1