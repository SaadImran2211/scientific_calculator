from tkinter import *
import math as m

# Window setup
window = Tk()
window.title("Calculator")
window.geometry("385x630+470+20")
window.config(bg="gray11")
window.resizable(False, False)

# Functions
def close():
    window.destroy()

def clear():
    entry.delete(0, END)

def back():
    last_number = len(entry.get()) - 1
    entry.delete(last_number)

def press(input):
    length = len(entry.get())
    entry.insert(length, str(input))

def evaluate():
    try:
        expression = entry.get()

        expression = expression.replace("sin", "m.sin")
        expression = expression.replace("cos", "m.cos")
        expression = expression.replace("tan", "m.tan")
        expression = expression.replace("sqrt", "m.sqrt")
        expression = expression.replace("log", "m.log10")
        expression = expression.replace("ln", "m.log")
        expression = expression.replace("pi", str(m.pi))
        expression = expression.replace("e", str(m.e))
        expression = expression.replace("deg", "m.degrees")
        expression = expression.replace("rad", "m.radians")
        expression = expression.replace("fac", "m.factorial")

        result = eval(expression)
        entry.delete(0, END)
        entry.insert(0, str(result))
    except Exception:
        entry.delete(0, END)
        entry.insert(0, "Error")


entry_string = StringVar()
entry = Entry(window, textvariable=entry_string, foreground="white",
              background="gray20", border=0, font=("Bahnscrift SemiBold", 26))
entry.grid(columnspan=4, ipady=15)


font_value = ("Calibri", 18)

# Row 1
Button(window, text="tan", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("tan(")).grid(row=1, column=0, sticky=E+W, ipady=5)
Button(window, text="cos", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("cos(")).grid(row=1, column=1, sticky=E+W, ipady=5)
Button(window, text="sin", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("sin(")).grid(row=1, column=2, sticky=E+W, ipady=5)
Button(window, text="sqrt", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("sqrt(")).grid(row=1, column=3, sticky=E+W, ipady=5)

# Row 2
Button(window, text="log", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("log(")).grid(row=2, column=0, sticky=E+W, ipady=5)
Button(window, text="ln", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("ln(")).grid(row=2, column=1, sticky=E+W, ipady=5)
Button(window, text="deg", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("deg(")).grid(row=2, column=2, sticky=E+W, ipady=5)
Button(window, text="rad", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("rad(")).grid(row=2, column=3, sticky=E+W, ipady=5)

# Row 3
Button(window, text="fac", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("fac(")).grid(row=3, column=0, sticky=E+W, ipady=5)
Button(window, text="**", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("**")).grid(row=3, column=1, sticky=E+W, ipady=5)
Button(window, text="%", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("%")).grid(row=3, column=2, sticky=E+W, ipady=5)
Button(window, text="pi", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("pi")).grid(row=3, column=3, sticky=E+W, ipady=5)

# Row 4
Button(window, text="C", fg="DarkOrange1", bg="gray5", font=font_value,
       relief=SOLID, command=clear).grid(row=4, column=0, columnspan=2, sticky=E+W, ipady=5)
Button(window, text="<--", fg="DarkOrange1", bg="gray5", font=font_value,
       relief=SOLID, command=back).grid(row=4, column=2, columnspan=2, sticky=E+W, ipady=5)

# Row 5
Button(window, text="7", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press(7)).grid(row=5, column=0, sticky=E+W, ipady=5)
Button(window, text="8", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press(8)).grid(row=5, column=1, sticky=E+W, ipady=5)
Button(window, text="9", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press(9)).grid(row=5, column=2, sticky=E+W, ipady=5)
Button(window, text="/", fg="DarkOrange1", bg="gray5", font=font_value,
       relief=SOLID, command=lambda: press("/")).grid(row=5, column=3, sticky=E+W, ipady=5)

# Row 6
Button(window, text="4", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press(4)).grid(row=6, column=0, sticky=E+W, ipady=5)
Button(window, text="5", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press(5)).grid(row=6, column=1, sticky=E+W, ipady=5)
Button(window, text="6", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press(6)).grid(row=6, column=2, sticky=E+W, ipady=5)
Button(window, text="*", fg="DarkOrange1", bg="gray5", font=font_value,
       relief=SOLID, command=lambda: press("*")).grid(row=6, column=3, sticky=E+W, ipady=5)

# Row 7
Button(window, text="1", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press(1)).grid(row=7, column=0, sticky=E+W, ipady=5)
Button(window, text="2", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press(2)).grid(row=7, column=1, sticky=E+W, ipady=5)
Button(window, text="3", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press(3)).grid(row=7, column=2, sticky=E+W, ipady=5)
Button(window, text="-", fg="DarkOrange1", bg="gray5", font=font_value,
       relief=SOLID, command=lambda: press("-")).grid(row=7, column=3, sticky=E+W, ipady=5)

# Row 8
Button(window, text=".", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press(".")).grid(row=8, column=0, sticky=E+W, ipady=5)
Button(window, text="0", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press(0)).grid(row=8, column=1, sticky=E+W, ipady=5)
Button(window, text="e", fg="DarkOrange1", bg="gray11", font=font_value,
       relief=SOLID, command=lambda: press("e")).grid(row=8, column=2, sticky=E+W, ipady=5)
Button(window, text="+", fg="DarkOrange1", bg="gray5", font=font_value,
       relief=SOLID, command=lambda: press("+")).grid(row=8, column=3, sticky=E+W, ipady=5)

# Row 9
Button(window, text="=", fg="white", bg="DarkOrange1", font=font_value,
       relief=SOLID, command=evaluate).grid(row=9, column=0, columnspan=3, sticky=E+W, ipady=5)
Button(window, text="Close", fg="DarkOrange1", bg="gray5", font=font_value,
       relief=SOLID, command=close).grid(row=9, column=3, sticky=E+W, ipady=5)

mainloop()
