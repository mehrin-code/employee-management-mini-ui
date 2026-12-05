import tkinter as tk
root=tk.Tk()
root.title("employee management")
root.geometry("900x550")

sidebar=tk.Frame(root,width=200,bg="lightgray")
sidebar.pack(side="left",fill="y")
sidebar.pack_propagate(False)

content_frame=tk.Frame(root,bg="white")
content_frame.pack(side="right",fill="both",expand=True)
employee_button=tk.Button(sidebar,text="employee")
developer_button=tk.Button(sidebar,text="developer")
manager_button=tk.Button(sidebar,text="manager")

employee_button.pack(fill="x",padx=12,pady=12)
developer_button.pack(fill="x",padx=12,pady=12)
manager_button.pack(fill="x",padx=12,pady=12)
def clear_content():
    for widget in content_frame.winfo_children():
        widget.destroy()
def show_employee():
    clear_content()
    title=tk.Label(
        content_frame,
        text="employee section",
        font=("arial",22),
        bg="white"
    )
    title.pack(pady=50)
def show_developer(): 
    clear_content()
    title=tk.Label(
        content_frame,
        text="developer section",
        font=("arial",22),
        bg="white"
    )
    title.pack(pady=50)
def show_manager(): 
    clear_content()
    title=tk.Label(
        content_frame,
        text="manager section",
        font=("arial",22),
        bg="white"
    )
    title.pack(pady=50)
employee_button.config(command=show_employee)
developer_button.config(command=show_developer)
manager_button.config(command=show_manager)          

root.mainloop()