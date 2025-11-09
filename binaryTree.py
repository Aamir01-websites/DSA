lst = [15,4,20,8,17,451,548]
sorted_lst = sorted(lst)

print("Hi I'm BST not BTS , B S T created by Aamir")
print('\nI guess the number which you think in your mind')
print("\nBut I need your help by answering just Yes or No for my questions\n")

while True:
    if len(sorted_lst)>2:
        print(f'Is it {sorted_lst[-2]} ?')
    else:
        print(f'It is {sorted_lst[0]}')
        break

    yN = input('y/n : ')
    if yN.lower()=='y':
        break

    print("is it lower (y/n) : ",end='')
    lH = input()

    if lH.lower() == 'n':
        print(f'It is {max(sorted_lst)}')
        break
    else:
        sorted_lst.remove(sorted_lst[-2])
        sorted_lst.remove(max(sorted_lst))