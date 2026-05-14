import tkinter as tk
import random
import string

def generate_password():
    # Get the length from the entry, default to 12 if empty/invalid
    try:
        length = int(length_entry.get())
    except ValueError:
        length = 12
    
    # Define the characters to use
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate the random string
    password = "".join(random.choice(characters) for _ in range(length))
    
    # Clear the display and insert the new password
    result_entry.delete(0, tk.END)
    result_entry.insert(0, password)

# --- UI Setup ---
window = tk.Tk()
window.title("PassGen - Secure Password Generator")
window.geometry("400x300")
window.config(padx=20, pady=20)

# Title Label
title_label = tk.Label(text="Password Generator", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Length Input Section
length_frame = tk.Frame(master=window)
length_frame.pack(pady=10)

tk.Label(master=length_frame, text="Password Length: ").pack(side=tk.LEFT)
length_entry = tk.Entry(master=length_frame, width=5)
length_entry.insert(0, "12") # Default value
length_entry.pack(side=tk.LEFT)

# Generate Button
# We use the 'command' attribute to trigger our function
gen_button = tk.Button(
    text="Generate Password", 
    bg="black", 
    fg="white", 
    font=("Arial", 10, "bold"),
    command=generate_password
)
gen_button.pack(pady=15)

# Result Entry (where the password appears)
result_entry = tk.Entry(
    font=("Courier", 12), 
    width=30, 
    justify='center',
    fg="blue"
)
result_entry.pack(pady=10)

window.mainloop()