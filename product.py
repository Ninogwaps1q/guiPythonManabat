from tkinter import *
from tkinter.ttk import Treeview, Style

window = Tk()
window.title("Product")
window.geometry("600x300")

input = Frame(window)
input.pack(pady = 20)

Label(input, text = "Product Name").grid(row = 0, column = 0, padx = 5, pady = 5)
pName = StringVar()
eName = Entry(input, textvariable=pName, width = 20)
eName.grid(row = 1, column = 0, padx = 5)

Label(input, text = "Product Price").grid(row = 0, column = 1, padx = 5, pady = 5)
pPrice = StringVar()
ePrice = Entry(input, textvariable = pPrice, width = 20)
ePrice.grid(row=1, column=1, padx = 5)

Label(input, text = "Product Stock").grid(row = 0, column = 2, padx = 5, pady = 5)
pStock = StringVar()
eStock = Entry(input, textvariable =  pStock, width = 20)
eStock.grid(row = 1, column = 2, padx = 5)

Button(
    window,
    text = "ADD PRODUCT", bg = "pink",
    command = lambda: (
        output.insert(
            "",
            "end",
            values = (pName.get(), pPrice.get(), pStock.get())
        ),
        pName.set(""),
        pPrice.set(""),
        pStock.set("")
    )
).pack(pady = (0, 20))

style = Style()
style.configure("Treeview", background = "pink")
style.map("Treeview", background = [("selected", "lightyellow")], foreground = [("selected", "black")])

columns  = ("name", "price", "stock")
output = Treeview(window, columns=columns, show="headings", height=5)
output.heading("name", text = "Product Name")
output.heading("price", text = "Product Price")
output.heading("stock", text = "Product Stock")

output.column("name", anchor = "center")
output.column("price", anchor = "center")
output.column("stock", anchor = "center")

output.pack()
window.mainloop()