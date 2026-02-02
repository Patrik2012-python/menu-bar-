from tkinter import *

#this will create output window
window = Tk()

#a title for the window
window.title('google.com')
#window size
window.geometry('600x600')
#bg color
window.configure(bg='grey')

#creating the menu bar
menu_bar = Menu(window)
window.config(menu=menu_bar)

#add a file menu
file_menu= Menu(menu_bar,tearoff=0)
file_menu.add_command(label='New')
file_menu.add_command(label='Open')
file_menu.add_separator()
file_menu.add_command(label='save')
file_menu.add_command(label='Close',command=window.quit)
menu_bar.add_cascade(label='File',menu=file_menu)

#add a edit menu
edit_menu = Menu(menu_bar,tearoff=0)
edit_menu.add_command(label='Undo           Ctrl+Z')
edit_menu.add_command(label='Redo           Ctrl+Y')
edit_menu.add_separator()
edit_menu.add_command(label='Cut          Ctrl+X')
edit_menu.add_command(label='Copy           Ctrl+c')
edit_menu.add_command(label='Paste           Ctrl+V')
menu_bar.add_cascade(label='Edit',menu=edit_menu)


#add a selection menu
selection_menu = Menu(menu_bar,tearoff=0)
selection_menu.add_command(label='Select all         Ctrl+A')
selection_menu.add_command(label='Expand selection')
selection_menu.add_separator()
selection_menu.add_command(label='Shrink selection')
selection_menu.add_command(label='Copy line up')
selection_menu.add_command(label='Copy line down')
menu_bar.add_cascade(label='Selection',menu=selection_menu)

#add a help menu
help_menu = Menu(menu_bar,tearoff=0)
help_menu.add_command(label='Welcome')
help_menu.add_command(label='Show all commands      Ctrl+Shift+P')
help_menu.add_separator()
help_menu.add_command(label='Documentation')
help_menu.add_command(label='Editor playground')
help_menu.add_command(label='Open walkthrough')
menu_bar.add_cascade(label='Help',menu=help_menu)



window.mainloop()

