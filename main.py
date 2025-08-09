from tkinter import *

window = Tk() #Instantiate the main window
window.geometry("800x500") #Set the size of the window
window.title("Spotless Drycleaner") #Set the title of the window

icon = PhotoImage(file='washingmachine.png')
window.iconphoto(True, icon)

window.mainloop() #Display window and listen for events
