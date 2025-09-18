#!/usr/bin/env python3
import tkinter as tk
from tkinter import ttk, messagebox
import math

class CalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        
        # Configure the window
        self.title("Python Calculator")
        self.geometry("400x600")
        self.configure(bg="#f0f0f0")
        self.resizable(False, False)
        
        # Variables
        self.current_expression = ""
        self.total_expression = ""
        self.is_scientific = False
        
        # Create the display frame
        self.create_display_frame()
        
        # Create the buttons frame
        self.create_buttons_frame()
        
        # Create the menu
        self.create_menu()
        
        # Bind keyboard events
        self.bind_keys()
    
    def create_display_frame(self):
        display_frame = tk.Frame(self, height=100, bg="#f0f0f0")
        display_frame.pack(expand=True, fill="both")
        
        # Expression label (shows the current calculation)
        self.total_expression_label = tk.Label(
            display_frame, 
            text=self.total_expression, 
            anchor="e", 
            bg="#f0f0f0",
            fg="#555", 
            padx=24, 
            font=("Arial", 14)
        )
        self.total_expression_label.pack(expand=True, fill="both")
        
        # Result label (shows the result)
        self.current_expression_label = tk.Label(
            display_frame, 
            text=self.current_expression, 
            anchor="e", 
            bg="#f0f0f0",
            fg="#000", 
            padx=24, 
            font=("Arial", 24, "bold")
        )
        self.current_expression_label.pack(expand=True, fill="both")
    
    def create_buttons_frame(self):
        self.buttons_frame = tk.Frame(self, bg="#f0f0f0")
        self.buttons_frame.pack(expand=True, fill="both")
        
        # Create basic calculator buttons
        self.create_basic_buttons()
    
    def create_basic_buttons(self):
        # Clear the frame first
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()
        
        # Define buttons layout
        buttons = [
            ("C", 1, 0, 1, "#ffb366"), ("±", 1, 1, 1, "#ffb366"), ("%", 1, 2, 1, "#ffb366"), ("÷", 1, 3, 1, "#ff8c1a"),
            ("7", 2, 0, 1, "#ffffff"), ("8", 2, 1, 1, "#ffffff"), ("9", 2, 2, 1, "#ffffff"), ("×", 2, 3, 1, "#ff8c1a"),
            ("4", 3, 0, 1, "#ffffff"), ("5", 3, 1, 1, "#ffffff"), ("6", 3, 2, 1, "#ffffff"), ("-", 3, 3, 1, "#ff8c1a"),
            ("1", 4, 0, 1, "#ffffff"), ("2", 4, 1, 1, "#ffffff"), ("3", 4, 2, 1, "#ffffff"), ("+", 4, 3, 1, "#ff8c1a"),
            ("0", 5, 0, 2, "#ffffff"), (".", 5, 2, 1, "#ffffff"), ("=", 5, 3, 1, "#ff8c1a")
        ]
        
        # Create buttons
        for (text, row, col, colspan, bg_color) in buttons:
            self.create_button(text, lambda x=text: self.add_to_expression(x), row, col, colspan, bg_color)
    
    def create_scientific_buttons(self):
        # Clear the frame first
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()
        
        # Define scientific buttons layout
        buttons = [
            ("C", 1, 0, 1, "#ffb366"), ("±", 1, 1, 1, "#ffb366"), ("%", 1, 2, 1, "#ffb366"), ("÷", 1, 3, 1, "#ff8c1a"),
            ("sin", 2, 0, 1, "#e6e6e6"), ("cos", 2, 1, 1, "#e6e6e6"), ("tan", 2, 2, 1, "#e6e6e6"), ("×", 2, 3, 1, "#ff8c1a"),
            ("log", 3, 0, 1, "#e6e6e6"), ("ln", 3, 1, 1, "#e6e6e6"), ("√", 3, 2, 1, "#e6e6e6"), ("-", 3, 3, 1, "#ff8c1a"),
            ("x²", 4, 0, 1, "#e6e6e6"), ("x³", 4, 1, 1, "#e6e6e6"), ("xʸ", 4, 2, 1, "#e6e6e6"), ("+", 4, 3, 1, "#ff8c1a"),
            ("(", 5, 0, 1, "#e6e6e6"), (")", 5, 1, 1, "#e6e6e6"), ("π", 5, 2, 1, "#e6e6e6"), ("=", 5, 3, 1, "#ff8c1a"),
            ("7", 6, 0, 1, "#ffffff"), ("8", 6, 1, 1, "#ffffff"), ("9", 6, 2, 1, "#ffffff"), ("n!", 6, 3, 1, "#e6e6e6"),
            ("4", 7, 0, 1, "#ffffff"), ("5", 7, 1, 1, "#ffffff"), ("6", 7, 2, 1, "#ffffff"), ("e", 7, 3, 1, "#e6e6e6"),
            ("1", 8, 0, 1, "#ffffff"), ("2", 8, 1, 1, "#ffffff"), ("3", 8, 2, 1, "#ffffff"), ("DEL", 8, 3, 1, "#e6e6e6"),
            ("0", 9, 0, 2, "#ffffff"), (".", 9, 2, 1, "#ffffff"), ("ANS", 9, 3, 1, "#e6e6e6")
        ]
        
        # Create buttons
        for (text, row, col, colspan, bg_color) in buttons:
            self.create_button(text, lambda x=text: self.add_to_expression(x), row, col, colspan, bg_color)
    
    def create_button(self, text, command, row, col, colspan, bg_color):
        button = tk.Button(
            self.buttons_frame,
            text=text,
            bg=bg_color,
            fg="black",
            font=("Arial", 14),
            borderwidth=0,
            command=command
        )
        button.grid(row=row, column=col, columnspan=colspan, padx=1, pady=1, sticky="nsew")
        
        # Configure grid weights
        self.buttons_frame.grid_columnconfigure(col, weight=1)
        self.buttons_frame.grid_rowconfigure(row, weight=1)
    
    def create_menu(self):
        menu_bar = tk.Menu(self)
        
        # Calculator type menu
        calculator_menu = tk.Menu(menu_bar, tearoff=0)
        calculator_menu.add_command(label="Basic", command=self.switch_to_basic)
        calculator_menu.add_command(label="Scientific", command=self.switch_to_scientific)
        menu_bar.add_cascade(label="Calculator Type", menu=calculator_menu)
        
        # Help menu
        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        menu_bar.add_cascade(label="Help", menu=help_menu)
        
        self.config(menu=menu_bar)
    
    def bind_keys(self):
        # Bind number keys
        for key in "0123456789":
            self.bind(key, lambda event, digit=key: self.add_to_expression(digit))
        
        # Bind operator keys
        self.bind("+", lambda event: self.add_to_expression("+"))
        self.bind("-", lambda event: self.add_to_expression("-"))
        self.bind("*", lambda event: self.add_to_expression("×"))
        self.bind("/", lambda event: self.add_to_expression("÷"))
        
        # Bind other keys
        self.bind(".", lambda event: self.add_to_expression("."))
        self.bind("<Return>", lambda event: self.evaluate())
        self.bind("<BackSpace>", lambda event: self.backspace())
        self.bind("<Escape>", lambda event: self.clear())
    
    def add_to_expression(self, value):
        if value == "C":
            self.clear()
            return
        elif value == "=":
            self.evaluate()
            return
        elif value == "±":
            self.negate()
            return
        elif value == "DEL":
            self.backspace()
            return
        elif value == "ANS":
            if self.total_expression and not self.current_expression:
                self.current_expression = self.total_expression
                self.update_display()
            return
        
        # Handle scientific functions
        elif value in ["sin", "cos", "tan", "log", "ln", "√"]:
            self.current_expression += value + "("
        elif value == "x²":
            self.current_expression += "^2"
        elif value == "x³":
            self.current_expression += "^3"
        elif value == "xʸ":
            self.current_expression += "^"
        elif value == "π":
            self.current_expression += "π"
        elif value == "e":
            self.current_expression += "e"
        elif value == "n!":
            self.current_expression += "!"
        else:
            # Replace symbols for calculation
            if value == "×":
                self.current_expression += "*"
            elif value == "÷":
                self.current_expression += "/"
            else:
                self.current_expression += value
        
        self.update_display()
    
    def clear(self):
        self.current_expression = ""
        self.total_expression = ""
        self.update_display()
    
    def backspace(self):
        self.current_expression = self.current_expression[:-1]
        self.update_display()
    
    def negate(self):
        if self.current_expression and self.current_expression[0] == "-":
            self.current_expression = self.current_expression[1:]
        else:
            self.current_expression = "-" + self.current_expression
        self.update_display()
    
    def evaluate(self):
        try:
            # Replace scientific symbols with their Python equivalents
            expression = self.current_expression
            expression = expression.replace("π", str(math.pi))
            expression = expression.replace("e", str(math.e))
            
            # Handle factorial
            while "!" in expression:
                i = expression.find("!")
                # Find the number before !
                j = i - 1
                num = ""
                while j >= 0 and (expression[j].isdigit() or expression[j] == "."):
                    num = expression[j] + num
                    j -= 1
                if num:
                    factorial_value = math.factorial(int(float(num)))
                    expression = expression[:j+1] + str(factorial_value) + expression[i+1:]
                else:
                    raise ValueError("Invalid factorial expression")
            
            # Handle scientific functions
            for func in ["sin", "cos", "tan", "log", "ln", "√"]:
                while func + "(" in expression:
                    start = expression.find(func + "(")
                    # Find the matching closing parenthesis
                    count = 1
                    end = start + len(func) + 1
                    while count > 0 and end < len(expression):
                        if expression[end] == "(":
                            count += 1
                        elif expression[end] == ")":
                            count -= 1
                        end += 1
                    
                    if count == 0:
                        # Extract the argument
                        arg_expr = expression[start+len(func)+1:end-1]
                        # Recursively evaluate the argument
                        arg_value = eval(arg_expr)
                        
                        # Apply the function
                        if func == "sin":
                            result = math.sin(arg_value)
                        elif func == "cos":
                            result = math.cos(arg_value)
                        elif func == "tan":
                            result = math.tan(arg_value)
                        elif func == "log":
                            result = math.log10(arg_value)
                        elif func == "ln":
                            result = math.log(arg_value)
                        elif func == "√":
                            result = math.sqrt(arg_value)
                        
                        # Replace in the expression
                        expression = expression[:start] + str(result) + expression[end:]
                    else:
                        raise ValueError(f"Mismatched parentheses in {func} function")
            
            # Handle power operations
            expression = expression.replace("^", "**")
            
            # Evaluate the expression
            result = eval(expression)
            
            # Update display
            self.total_expression = str(result)
            self.current_expression = ""
            self.update_display()
            
        except Exception as e:
            self.total_expression = "Error"
            self.current_expression = ""
            self.update_display()
            messagebox.showerror("Error", str(e))
    
    def update_display(self):
        self.total_expression_label.config(text=self.total_expression)
        self.current_expression_label.config(text=self.current_expression)
    
    def switch_to_basic(self):
        self.is_scientific = False
        self.geometry("400x500")
        self.create_basic_buttons()
    
    def switch_to_scientific(self):
        self.is_scientific = True
        self.geometry("400x700")
        self.create_scientific_buttons()
    
    def show_about(self):
        messagebox.showinfo(
            "About Python Calculator",
            "Python Calculator with Tkinter\n\n" +
            "A calculator application with basic and scientific functions\n" +
            "Created using Python and Tkinter"
        )

if __name__ == "__main__":
    app = CalculatorApp()
    app.mainloop()