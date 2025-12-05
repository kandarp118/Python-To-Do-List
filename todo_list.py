import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, master):
        self.master = master
        master.title("Python To-Do List App")
        master.geometry("400x450")
        master.config(bg="#f0f0f0")

        self.tasks = []

        input_frame = tk.Frame(master, bg="#f0f0f0")
        input_frame.pack(pady=10, padx=10, fill="x")

        self.task_input = tk.Entry(input_frame, width=30, font=('Helvetica', 12))
        self.task_input.pack(side=tk.LEFT, padx=(0, 10), ipady=5, expand=True, fill="x")
        self.task_input.focus()

        add_button = tk.Button(input_frame, text="Add Task", command=self.add_task,
                               bg="#4CAF50", fg="white", font=('Helvetica', 10, 'bold'),
                               activebackground="#45a049", padx=10)
        add_button.pack(side=tk.RIGHT)

        list_frame = tk.Frame(master)
        list_frame.pack(pady=10, padx=10, fill="both", expand=True)

        self.task_listbox = tk.Listbox(list_frame, height=15, selectmode=tk.SINGLE,
                                       font=('Helvetica', 12), bd=0,
                                       highlightthickness=0, relief='flat')

        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL)
        self.task_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.task_listbox.yview)

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.task_listbox.pack(side=tk.LEFT, fill="both", expand=True)

        button_frame = tk.Frame(master, bg="#f0f0f0")
        button_frame.pack(pady=10)

        delete_button = tk.Button(button_frame, text="Delete Task", command=self.delete_task,
                                 bg="#f44336", fg="white", font=('Helvetica', 10, 'bold'),
                                 activebackground="#e53935")
        delete_button.pack(side=tk.LEFT, padx=10)

        complete_button = tk.Button(button_frame, text="Mark Complete", command=self.mark_complete,
                                     bg="#2196F3", fg="white", font=('Helvetica', 10, 'bold'),
                                     activebackground="#1e88e5")
        complete_button.pack(side=tk.LEFT, padx=10)

    def add_task(self):
        task_text = self.task_input.get().strip()
        if task_text:
            self.tasks.append({'text': task_text, 'complete': False})
            self.update_listbox()
            self.task_input.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "You must enter a task.")

    def delete_task(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
            del self.tasks[selected_index]
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Warning", "You must select a task to delete.")

    def mark_complete(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
            self.tasks[selected_index]['complete'] = True
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Warning", "You must select a task to mark complete.")

    def update_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for i, task in enumerate(self.tasks):
            display_text = task['text']
            self.task_listbox.insert(tk.END, display_text)

            if task['complete']:
                self.task_listbox.itemconfig(i, {'fg': 'gray'})
                self.task_listbox.delete(i)
                self.task_listbox.insert(i, f"{display_text} [DONE]")
                self.task_listbox.itemconfig(i, {'fg': '#888888'})

if __name__ == '__main__':
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
