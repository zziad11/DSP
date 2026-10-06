import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
import os
import matplotlib.pyplot as plt

from reader import read_signal_from_file
from operations import (
    add_signals,
    multiply_signal,
    subtract_signals,
    shift_signal,
    fold_signal
)


class DSPApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Digital Signal Processing - Task 1")
        self.root.geometry("1000x700")

        self.signals = []

        self.create_gui()

    def create_gui(self):

        title = tk.Label(
            self.root,
            text="Digital Signal Processing - Task 1",
            font=("Arial", 20, "bold")
        )

        title.pack(pady=15)

        file_frame = tk.LabelFrame(
            self.root,
            text="Signal Input",
            padx=10,
            pady=10
        )

        file_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        load_button = tk.Button(
            file_frame,
            text="Load Signal",
            width=20,
            command=self.load_signal
        )

        load_button.grid(
            row=0,
            column=0,
            padx=5
        )

        self.signal_list = tk.Listbox(
            file_frame,
            height=5,
            width=70,
            selectmode=tk.EXTENDED
        )

        self.signal_list.grid(
            row=0,
            column=1,
            padx=10
        )

   

        display_frame = tk.LabelFrame(
            self.root,
            text="Display",
            padx=10,
            pady=10
        )

        display_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        display_button = tk.Button(
            display_frame,
            text="Display Selected Signal",
            width=25,
            command=self.display_selected_signal
        )

        display_button.grid(
            row=0,
            column=0,
            padx=5
        )

  

        addition_frame = tk.LabelFrame(
            self.root,
            text="Addition",
            padx=10,
            pady=10
        )

        addition_frame.pack(
            fill="x",
            padx=20,
            pady=5
        )

        add_button = tk.Button(
            addition_frame,
            text="Add Selected Signals",
            width=25,
            command=self.add_selected_signals
        )

        add_button.pack()

 

        multiply_frame = tk.LabelFrame(
            self.root,
            text="Amplitude Scaling",
            padx=10,
            pady=10
        )

        multiply_frame.pack(
            fill="x",
            padx=20,
            pady=5
        )

        tk.Label(
            multiply_frame,
            text="Constant:"
        ).pack(
            side="left",
            padx=5
        )

        self.constant_entry = tk.Entry(
            multiply_frame,
            width=10
        )

        self.constant_entry.pack(
            side="left",
            padx=5
        )

        multiply_button = tk.Button(
            multiply_frame,
            text="Multiply Selected Signal",
            width=25,
            command=self.multiply_selected_signal
        )

        multiply_button.pack(
            side="left",
            padx=10
        )

  

        subtraction_frame = tk.LabelFrame(
            self.root,
            text="Subtraction",
            padx=10,
            pady=10
        )

        subtraction_frame.pack(
            fill="x",
            padx=20,
            pady=5
        )

        subtraction_button = tk.Button(
            subtraction_frame,
            text="Subtract Selected Signals",
            width=25,
            command=self.subtract_selected_signals
        )

        subtraction_button.pack()



        shift_frame = tk.LabelFrame(
            self.root,
            text="Delay / Advance",
            padx=10,
            pady=10
        )

        shift_frame.pack(
            fill="x",
            padx=20,
            pady=5
        )

        tk.Label(
            shift_frame,
            text="k:"
        ).pack(
            side="left",
            padx=5
        )

        self.shift_entry = tk.Entry(
            shift_frame,
            width=10
        )

        self.shift_entry.pack(
            side="left",
            padx=5
        )

        shift_button = tk.Button(
            shift_frame,
            text="Apply Shift",
            width=20,
            command=self.shift_selected_signal
        )

        shift_button.pack(
            side="left",
            padx=10
        )



        fold_frame = tk.LabelFrame(
            self.root,
            text="Folding",
            padx=10,
            pady=10
        )

        fold_frame.pack(
            fill="x",
            padx=20,
            pady=5
        )

        fold_button = tk.Button(
            fold_frame,
            text="Fold / Reverse Signal",
            width=25,
            command=self.fold_selected_signal
        )

        fold_button.pack()



    def load_signal(self):

        filename = filedialog.askopenfilename(
            title="Select Signal File",
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if not filename:
            return

        try:

            indices, values = read_signal_from_file(filename)

            signal_name = os.path.basename(filename)

            self.signals.append(
                {
                    "name": signal_name,
                    "indices": indices,
                    "values": values
                }
            )

            self.signal_list.insert(
                tk.END,
                signal_name
            )

            messagebox.showinfo(
                "Success",
                "Signal loaded successfully!"
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                f"Could not read signal:\n{e}"
            )



    def display_signal(self, indices, values, title):

        plt.figure(figsize=(9, 5))

        plt.stem(
            indices,
            values
        )

        plt.title(title)

        plt.xlabel("n")

        plt.ylabel("Amplitude")

        plt.grid(True)

        plt.show()

    def display_selected_signal(self):

        selected = self.signal_list.curselection()

        if len(selected) != 1:

            messagebox.showwarning(
                "Warning",
                "Please select exactly one signal."
            )

            return

        signal = self.signals[selected[0]]

        self.display_signal(
            signal["indices"],
            signal["values"],
            signal["name"]
        )



    def add_selected_signals(self):

        selected = self.signal_list.curselection()

        if len(selected) < 2:

            messagebox.showwarning(
                "Warning",
                "Please select at least two signals."
            )

            return

        selected_signals = []

        for index in selected:

            signal = self.signals[index]

            selected_signals.append(
                (
                    signal["indices"],
                    signal["values"]
                )
            )

        result_indices, result_values = add_signals(
            selected_signals
        )

        self.display_signal(
            result_indices,
            result_values,
            "Addition Result"
        )


    def multiply_selected_signal(self):

        selected = self.signal_list.curselection()

        if len(selected) != 1:

            messagebox.showwarning(
                "Warning",
                "Please select exactly one signal."
            )

            return

        try:

            constant = float(
                self.constant_entry.get()
            )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter a valid number."
            )

            return

        signal = self.signals[selected[0]]

        result_indices, result_values = multiply_signal(
            signal["indices"],
            signal["values"],
            constant
        )

        self.display_signal(
            result_indices,
            result_values,
            f"Amplitude Scaling x {constant}"
        )


    def subtract_selected_signals(self):

        selected = self.signal_list.curselection()

        if len(selected) != 2:

            messagebox.showwarning(
                "Warning",
                "Please select exactly two signals."
            )

            return

        signal1 = self.signals[selected[0]]

        signal2 = self.signals[selected[1]]

        result_indices, result_values = subtract_signals(
            (
                signal1["indices"],
                signal1["values"]
            ),
            (
                signal2["indices"],
                signal2["values"]
            )
        )

        self.display_signal(
            result_indices,
            result_values,
            "Subtraction Result"
        )



    def shift_selected_signal(self):

        selected = self.signal_list.curselection()

        if len(selected) != 1:

            messagebox.showwarning(
                "Warning",
                "Please select exactly one signal."
            )

            return

        try:

            k = int(
                self.shift_entry.get()
            )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter an integer value for k."
            )

            return

        signal = self.signals[selected[0]]

        result_indices, result_values = shift_signal(
            signal["indices"],
            signal["values"],
            k
        )

        self.display_signal(
            result_indices,
            result_values,
            f"Shifted Signal (k={k})"
        )



    def fold_selected_signal(self):

        selected = self.signal_list.curselection()

        if len(selected) != 1:

            messagebox.showwarning(
                "Warning",
                "Please select exactly one signal."
            )

            return

        signal = self.signals[selected[0]]

        result_indices, result_values = fold_signal(
            signal["indices"],
            signal["values"]
        )

        self.display_signal(
            result_indices,
            result_values,
            "Folded Signal x(-n)"
        )




if __name__ == "__main__":

    root = tk.Tk()

    app = DSPApp(root)

    root.mainloop()