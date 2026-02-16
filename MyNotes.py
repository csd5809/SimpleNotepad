import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog

#me tkinter ola ta gui stuff




def savecommand(mainpaneltxt, window, current_file):

    import os 

    #pairnoume to filepath
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
    filepath = filedialog.asksaveasfilename(
        title="Save file",
        filetypes=[("Text files", "*.txt"),("All files", "*.*")],
        defaultextension=".txt",  # 
        confirmoverwrite=True,
        initialdir=desktop_path      # 
    )

    #exception handling
    if not filepath:
        return current_file
    


    try:
        #edw apothikeuoyme oti exei grapsei o xristis
        content = mainpaneltxt.get("1.0", "end-1c")  


        #dimiourgei directory an den yparxei
        directory = os.path.dirname(filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)

        #anoigma arxeioy kai grapsimo
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        messagebox.showinfo("Success", f"File saved: {filepath}")  # epivevaiosi gia error
        print("Save")
        
        # ενημέρωση τίτλου με όνομα αρχείου
        filename = os.path.basename(filepath)
        window.title(f"Notes - {filename}")
        current_file[0] = filepath
        return filepath

    except FileNotFoundError:
        messagebox.showerror("Error", "Invalid directory. Check the path.")

    except Exception as e:
        messagebox.showerror("Error", f"Couldn't save : {e}")
    
    return current_file








def loadcommand(mainpaneltxt, window, current_file):
    filepath = filedialog.askopenfilename(
        title="Open file",
        filetypes=[("Text files", "*.txt"),("All files", "*.*")]
    )

    #exception handling
    if not filepath:
        return current_file
    


    try:
        #anoigma arxeioy gia grapsimo 
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        # svinei to palio 
        mainpaneltxt.delete("1.0", "end")  

        # grafei to neo
        mainpaneltxt.insert("1.0", content)  
        print("Load")
        
        # ενημέρωση τίτλου με όνομα αρχείου
        import os
        filename = os.path.basename(filepath)
        window.title(f"Notes - {filename}")
        current_file[0] = filepath
        return filepath

    except Exception as e:
        messagebox.showerror("Error", f"Couldn't load: {e}")
    
    return current_file


def increase_font(mainpaneltxt,currfont):
    currfont["size"] += 1
    mainpaneltxt.config(font=("Arial", currfont["size"]))

def decrease_font(mainpaneltxt,currfont):
    if currfont["size"] > 8:  # Ελάχιστο size 8
        currfont["size"] -= 1
    mainpaneltxt.config(font=("Arial", currfont["size"]))


#gia kalitero ui
def on_enter_button(event):
    event.widget.config(relief="raised")

def on_leave_button(event):
    event.widget.config(relief="flat")

    
    





def main():
    window = tk.Tk()
    window.title("Notes - Untitled")
    window.geometry("1500x800")

    currfont = {"size": 12} # to arxiko font size 
    current_file = [None]  # κρατάμε το όνομα του αρχείου 


    # to top toolbar gia ta koumpia
    topframe = tk.Frame(window,relief = "flat",bg="darkgray", height = 40)
    #to pack sto sosto meros
    topframe.pack(side= "top",fill ="x")

    

    #to main frame einai san panel pou bazoume ta ypoloipa(an yphrxe kai scrollbar)
    mainframe = tk.Frame(window)
    mainframe.pack(fill="both",expand= True)


    #to main text panel gia writting
    mainpaneltxt = tk.Text(mainframe,wrap="word",bg="lightgray",fg="black",undo=True)
    mainpaneltxt.pack(fill="both",expand=True)

    #ola ta koumpia pou xreiazomai
    savebtn = tk.Button(topframe,bg="darkgray",relief = "flat", activebackground="gray", activeforeground="black", text="Save",command = lambda: savecommand(mainpaneltxt, window, current_file))
    loadbtn = tk.Button(topframe,bg="darkgray",relief = "flat", activebackground="gray", activeforeground="black", text="Load",command = lambda: loadcommand(mainpaneltxt, window, current_file))
    savebtn.bind("<Enter>", on_enter_button)
    savebtn.bind("<Leave>", on_leave_button)
    loadbtn.bind("<Enter>", on_enter_button)
    loadbtn.bind("<Leave>", on_leave_button)


    #ola ta packs twn koumpiwn
    savebtn.pack(side= "left",anchor = "nw", pady=0, padx=0)
    loadbtn.pack(side= "left",anchor = "nw", pady=0,padx=0)

    
    #ta koumpia gia allagh font size
    increasebtn = tk.Button(topframe, text="+",relief = "flat",bg="darkgray", activebackground="gray", activeforeground="black", command=lambda: increase_font(mainpaneltxt,currfont))
    decreasebtn = tk.Button(topframe, text="-",relief = "flat",bg="darkgray", activebackground="gray", activeforeground="black", command=lambda: decrease_font(mainpaneltxt,currfont))
    increasebtn.bind("<Enter>", on_enter_button)
    increasebtn.bind("<Leave>", on_leave_button)
    decreasebtn.bind("<Enter>", on_enter_button)
    decreasebtn.bind("<Leave>", on_leave_button)
    increasebtn.pack(side="left", padx=2)
    decreasebtn.pack(side="left", padx=2)


    window.mainloop()










if __name__ == "__main__":
    main()

