from tkinter import *

root = Tk()
root.geometry('400x800')
root.config(background='black')
root.title('Calculator')

text = []

def update():
    display.config(text=text)

def get_ans():
    try:
        expr = ""
        for i in text:
            if i == 'X':
                expr += '*'
            elif i == '÷':
                expr += '/'
            else:
                expr += str(i)
        ans = eval(expr)
        text.clear()
        text.append(ans)
        update()
    except:
        text.clear()
        text.append("Error")
        update()

def multply():
    text.append('X')
    update()

def add():
    text.append('+')
    update()

def subtract():
    text.append('-')
    update()

def divide():
    text.append('÷')
    update()

def remove():
    text.clear()
    update()

def delete():
    if len(text) > 0:
        text.pop()
    update()

def click_9():
    text.append(9)
    update()

def click_8():
    text.append(8)
    update()

def click_7():
    text.append(7)
    update()

def click_6():
    text.append(6)
    update()

def click_5():
    text.append(5)
    update()

def click_4():
    text.append(4)
    update()

def click_3():
    text.append(3)
    update()

def click_2():
    text.append(2)
    update()

def click_1():
    text.append(1)
    update()

def click_0():
    text.append(0)
    update()

display = Label(root, text=text, bg='grey', fg='black', bd=15, width=20, height=6)
display.pack(side='top')

frame = Frame(root, background='black')
frame.pack()

num7 = Button(frame, text='7', bg='white', command=click_7)
num7.grid(row=1, column=0)

num8 = Button(frame, text='8', bg='white', command=click_8)
num8.grid(row=1, column=1)

num9 = Button(frame, text='9', bg='white', command=click_9)
num9.grid(row=1, column=2)

num4 = Button(frame, text='4', bg='white', command=click_4)
num4.grid(row=2, column=0)

num5 = Button(frame, text='5', bg='white', command=click_5)
num5.grid(row=2, column=1)

num6 = Button(frame, text='6', bg='white', command=click_6)
num6.grid(row=2, column=2)

num1 = Button(frame, text='1', bg='white', command=click_1)
num1.grid(row=3, column=0)

num2 = Button(frame, text='2', bg='white', command=click_2)
num2.grid(row=3, column=1)

num3 = Button(frame, text='3', bg='white', command=click_3)
num3.grid(row=3, column=2)

num0 = Button(frame, text='0', bg='white', command=click_0)
num0.grid(row=4, column=0)

delete_key = Button(frame, text='DEL', bg='white', command=delete)
delete_key.grid(row=1, column=3)

clear_key = Button(frame, text='AC', bg='white', command=remove)
clear_key.grid(row=1, column=4)

multiply_key = Button(frame, text='X', bg='white', command=multply)
multiply_key.grid(row=2, column=3)

add_key = Button(frame, text='+', bg='white', command=add)
add_key.grid(row=2, column=4)

subtract_key = Button(frame, text='-', bg='white', command=subtract)
subtract_key.grid(row=3, column=3)

divide_key = Button(frame, text='÷', bg='white', command=divide)
divide_key.grid(row=3, column=4)

execute = Button(frame, text='EXE', bg='white', command=get_ans)
execute.grid(row=4, column=4)

root.mainloop()