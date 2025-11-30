import tkinter as tk
from tkinter import messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Kalkulator Cerdas")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        # Tema (gelap)
        self.root.configure(bg='#121212')
        
        # Variabel untuk menyimpan ekspresi dan hasil
        self.expression = ""
        self.result = ""
        
        # Frame untuk display
        self.display_frame = tk.Frame(self.root, bg='#121212')
        self.display_frame.pack(expand=True, fill='both')
        
        # Display (Entry untuk input dan hasil)
        self.display = tk.Entry(self.display_frame, font=('Arial', 24), bg='#1e1e1e', fg='white', bd=0, justify='right')
        self.display.pack(expand=True, fill='both', padx=10, pady=10)
        self.display.insert(0, "0")
        
        # Frame untuk tombol
        self.button_frame = tk.Frame(self.root, bg='#121212')
        self.button_frame.pack(expand=True, fill='both')
        
        # Definisi tombol 
        buttons = [
            ['AC', 'C', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=', '√']
        ]
        
        # Warna tombol
        button_colors = {
            'number': '#333333',
            'operator': '#ff9500',
            'special': '#a6a6a6'
        }
        
        # Buat tombol dalam grid
        for row in range(len(buttons)):
            for col in range(len(buttons[row])):
                button_text = buttons[row][col]
                if button_text in ['AC', 'C', '%', '√']:
                    color = button_colors['special']
                elif button_text in ['/', '*', '-', '+', '=']:
                    color = button_colors['operator']
                else:
                    color = button_colors['number']
                
                button = tk.Button(self.button_frame, text=button_text, font=('Arial', 18), bg=color, fg='white', bd=0, 
                                   command=lambda text=button_text: self.on_button_click(text))
                button.grid(row=row, column=col, sticky='nsew', padx=1, pady=1)
        
        # Konfigurasi grid agar tombol mengisi ruang
        for i in range(5):
            self.button_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.button_frame.grid_columnconfigure(j, weight=1)
        
        # Bind keyboard untuk input
        self.root.bind('<Key>', self.on_key_press)
    
    def on_button_click(self, text):
        if text == 'AC':
            self.clear_all()
        elif text == 'C':
            self.clear_last()
        elif text == '=':
            self.calculate()
        elif text == '√':
            self.square_root()
        elif text == '%':
            self.percentage()
        else:
            self.append_to_expression(text)
    
    def on_key_press(self, event):
        key = event.char
        if key in '0123456789+-*/.':
            self.append_to_expression(key)
        elif key == '\r':  # Enter
            self.calculate()
        elif key == '\x08':  # Backspace
            self.clear_last()
    
    def append_to_expression(self, text):
        if self.display.get() == "0" and text not in '+-*/.':
            self.display.delete(0, tk.END)
        self.display.insert(tk.END, text)
        self.expression = self.display.get()
    
    def clear_all(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, "0")
        self.expression = ""
        self.result = ""
    
    def clear_last(self):
        current = self.display.get()
        if len(current) > 1:
            self.display.delete(len(current)-1, tk.END)
        else:
            self.display.delete(0, tk.END)
            self.display.insert(0, "0")
        self.expression = self.display.get()
    
    def calculate(self):
        try:
            self.result = str(eval(self.expression))
            self.display.delete(0, tk.END)
            self.display.insert(0, self.result)
            self.expression = self.result
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero")
            self.clear_all()
        except Exception as e:
            messagebox.showerror("Error", "Invalid expression")
            self.clear_all()
    
    def square_root(self):
        try:
            value = float(self.display.get())
            if value < 0:
                messagebox.showerror("Error", "Cannot take square root of negative number")
                return
            result = math.sqrt(value)
            self.display.delete(0, tk.END)
            self.display.insert(0, str(result))
            self.expression = str(result)
        except ValueError:
            messagebox.showerror("Error", "Invalid input for square root")
    
    def percentage(self):
        try:
            value = float(self.display.get())
            result = value / 100
            self.display.delete(0, tk.END)
            self.display.insert(0, str(result))
            self.expression = str(result)
        except ValueError:
            messagebox.showerror("Error", "Invalid input for percentage")

if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()
