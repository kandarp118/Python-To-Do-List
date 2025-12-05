import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, master):
        # 1. Main Setup
        self.master = master
        master.title("Python To-Do List App")
        master.geometry("400x450")
        master.config(bg="#f0f0f0") # Light gray background

        self.tasks = []

        # 2. Widgets
        
        # --- Task Input Frame ---
        input_frame = tk.Frame(master, bg="#f0f0f0")
        input_frame.pack(pady=10, padx=10, fill="x")

        self.task_input = tk.Entry(input_frame, width=30, font=('Helvetica', 12))
        self.task_input.pack(side=tk.LEFT, padx=(0, 10), ipady=5, expand=True, fill="x")
        self.task_input.focus() # Set focus to input box

        add_button = tk.Button(input_frame, text="Add Task", command=self.add_task, 
                               bg="#4CAF50", fg="white", font=('Helvetica', 10, 'bold'), 
                               activebackground="#45a049", padx=10)
        add_button.pack(side=tk.RIGHT)

        # --- Task Listbox ---
        list_frame = tk.Frame(master)
        list_frame.pack(pady=10, padx=10, fill="both", expand=True)

        self.task_listbox = tk.Listbox(list_frame, height=15, selectmode=tk.SINGLE, 
                                       font=('Helvetica', 12), bd=0, 
                                       highlightthickness=0, relief='flat')
        
        # Add a scrollbar
        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL)
        self.task_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.task_listbox.yview)

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.task_listbox.pack(side=tk.LEFT, fill="both", expand=True)

        # --- Action Buttons Frame ---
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

        # 3. Load previous tasks (optional: for persistence)
        # self.load_tasks() # Uncomment this if you implement saving/loading

    ## --- Core Functions ---

    def add_task(self):
        """Adds a new task from the input field to the listbox."""
        task_text = self.task_input.get().strip()
        if task_text:
            # Task format: (text, is_complete)
            self.tasks.append({'text': task_text, 'complete': False})
            self.update_listbox()
            self.task_input.delete(0, tk.END) # Clear the input box
        else:
            messagebox.showwarning("Warning", "You must enter a task.")

    def delete_task(self):
        """Deletes the selected task from the list."""
        try:
            # Get the index of the currently selected task
            selected_index = self.task_listbox.curselection()[0]
            
            # Remove the task from the internal list
            del self.tasks[selected_index]
            
            # Refresh the visual list
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Warning", "You must select a task to delete.")

    def mark_complete(self):
        """Marks the selected task as complete."""
        try:
            selected_index = self.task_listbox.curselection()[0]
            
            # Update the internal list status
            self.tasks[selected_index]['complete'] = True
            
            # Refresh the visual list
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("Warning", "You must select a task to mark complete.")

    def update_listbox(self):
        """Refreshes the Listbox content based on the internal self.tasks list."""
        self.task_listbox.delete(0, tk.END) # Clear all current items
        
        for i, task in enumerate(self.tasks):
            display_text = task['text']
            
            # Insert the task into the listbox
            self.task_listbox.insert(tk.END, display_text)
            
            # Apply color/strike-through for completed tasks
            if task['complete']:
                # Change the foreground color to a dimmer color (e.g., gray)
                self.task_listbox.itemconfig(i, {'fg': 'gray'})
                # Optionally, add a strikethrough effect (Tkinter styling is limited, 
                # but changing the font can simulate it, though complex)
                # A simple visual cue like " [DONE]" is often easier:
                self.task_listbox.delete(i) # Delete and re-insert with a visual marker
                self.task_listbox.insert(i, f"{display_text} [DONE]")
                self.task_listbox.itemconfig(i, {'fg': '#888888'}) # Darker gray

# Main execution block
if __name__ == '__main__':
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()