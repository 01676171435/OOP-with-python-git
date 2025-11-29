import pyautogui


height = int(input(
    "Enter the height of the pyramid the hight value will be grather than 0: "))

for i in range(1, height + 1):
    pyautogui.write('#' * i)
    pyautogui.press('enter')
