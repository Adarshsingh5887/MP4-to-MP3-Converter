import tkinter as tk
from tkinter import filedialog, messagebox
from moviepy.editor import VideoFileClip
import os
import hashlib
import pygame

# Function to hash passwords
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# User registration function
def register():
    reg_window = tk.Toplevel(root)
    reg_window.title("Register")
    reg_window.geometry("400x300")
    reg_window.configure(bg="red")  # Set background to red

    tk.Label(reg_window, text="Username:", bg="red", font=("Arial", 16)).pack(pady=10)
    reg_username_entry = tk.Entry(reg_window, font=("Arial", 16))
    reg_username_entry.pack(pady=5)

    tk.Label(reg_window, text="Password:", bg="red", font=("Arial", 16)).pack(pady=10)
    reg_password_entry = tk.Entry(reg_window, show="*", font=("Arial", 16))
    reg_password_entry.pack(pady=5)

    def save_user():
        username = reg_username_entry.get()
        password = reg_password_entry.get()
        if username and password:
            if not os.path.exists("users"):
                os.mkdir("users")
            if os.path.exists(f"users/{username}.txt"):
                messagebox.showerror("Error", "Username already exists!")
                return
            with open(f"users/{username}.txt", "w") as file:
                file.write(hash_password(password))
            messagebox.showinfo("Success", "User registered successfully!")
            reg_window.destroy()
        else:
            messagebox.showerror("Error", "Both fields are required!")

    tk.Button(reg_window, text="Register", command=save_user, font=("Arial", 16)).pack(pady=20)

# User login function
def login():
    username = username_entry.get()
    password = password_entry.get()
    if username and password:
        try:
            with open(f"users/{username}.txt", "r") as file:
                stored_password = file.read()
            if stored_password == hash_password(password):
                messagebox.showinfo("Login Success", "Welcome!")
                root.withdraw()
                video_conversion_window()
            else:
                messagebox.showerror("Login Failed", "Invalid username or password")
        except FileNotFoundError:
            messagebox.showerror("Login Failed", "User not found")
    else:
        messagebox.showerror("Error", "Both fields are required!")

# Function to create the video to audio conversion window
def video_conversion_window():
    vc_window = tk.Toplevel(root)
    vc_window.title("MP4 to MP3 Converter")
    vc_window.geometry("1000x720")
    vc_window.configure(bg="yellow")  # Set background to yellow

    tk.Label(vc_window, text="MP4 to MP3 Converter", font=("Arial", 28), fg="magenta", bg="yellow").place(relx=0.5, y=10, anchor='n')

    # Input video file entry and button
    tk.Label(vc_window, text="Input Video File:", bg="yellow", font=("Arial", 16)).place(relx=0.3, y=100, anchor='e')
    global input_video_entry
    input_video_entry = tk.Entry(vc_window, width=50, font=("Arial", 16))
    input_video_entry.place(relx=0.5, y=100, anchor='w')
    
    tk.Button(vc_window, text="Browse", command=browse_input_video, font=("Arial", 16)).place(relx=0.5, y=140, anchor='center')

    # Output audio file entry and button
    tk.Label(vc_window, text="Output Audio File:", bg="yellow", font=("Arial", 16)).place(relx=0.3, y=200, anchor='e')
    global output_audio_entry
    output_audio_entry = tk.Entry(vc_window, width=50, font=("Arial", 16))
    output_audio_entry.place(relx=0.5, y=200, anchor='w')
    
    tk.Button(vc_window, text="Browse", command=browse_output_audio, font=("Arial", 16)).place(relx=0.5, y=240, anchor='center')

    # Convert button
    tk.Button(vc_window, text="Convert", command=convert_video_to_audio, bg='green', fg='white', font=("Arial", 16)).place(relx=0.5, y=300, anchor='center')

    # Play button
    tk.Button(vc_window, text="Play Audio", command=play_audio, bg='blue', fg='white', font=("Arial", 16)).place(relx=0.4, y=360, anchor='center')

    # Stop button
    tk.Button(vc_window, text="Stop Audio", command=stop_audio, bg='red', fg='white', font=("Arial", 16)).place(relx=0.6, y=360, anchor='center')

    # Status label
    global status_label
    status_label = tk.Label(vc_window, text="", bg="yellow", font=("Arial", 16))
    status_label.place(relx=0.5, y=400, anchor='center')

# Function to convert video to audio
def convert_video_to_audio():
    input_file_path = input_video_entry.get()
    
    if not os.path.isfile(input_file_path):
        messagebox.showerror("Error", "Input video file does not exist.")
        return

    output_file_path = output_audio_entry.get()

    if not output_file_path:
        messagebox.showerror("Error", "Please specify an output audio file path.")
        return

    if not output_file_path.endswith(('.mp3', '.wav')):
        messagebox.showerror("Error", "Output file must be in .mp3 or .wav format.")
        return

    try:
        # Load the video and convert to audio
        video = VideoFileClip(input_file_path)
        audio = video.audio
        audio.write_audiofile(output_file_path)
        audio.close()
        video.close()
        
        status_label.config(text="Conversion completed!")

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

def play_audio():
    output_file_path = output_audio_entry.get()
    if not os.path.isfile(output_file_path):
        messagebox.showerror("Error", "Output audio file does not exist. Please convert first.")
        return
    pygame.mixer.init()
    pygame.mixer.music.load(output_file_path)
    pygame.mixer.music.play()

def stop_audio():
    pygame.mixer.music.stop()  # Stop audio playback
    status_label.config(text="Audio stopped.")

def browse_input_video():
    file_path = filedialog.askopenfilename(filetypes=[("Video Files", ".mp4;.mkv;.avi;.mov")])
    input_video_entry.delete(0, tk.END)
    input_video_entry.insert(0, file_path)

def browse_output_audio():
    file_path = filedialog.asksaveasfilename(defaultextension=".mp3", filetypes=[("Audio Files", ".mp3;.wav")])
    output_audio_entry.delete(0, tk.END)
    output_audio_entry.insert(0, file_path)

# Create the main login window
root = tk.Tk()
root.title("Login Page")
root.geometry("{0}x{1}+0+0".format(root.winfo_screenwidth(), root.winfo_screenheight()))
root.configure(bg="#282c34")

# Title and entry fields for login
tk.Label(root, text="Login", font=("Arial", 28), bg="#282c34", fg="#61dafb").pack(pady=50)
tk.Label(root, text="Username:", font=("Arial", 16), bg="#282c34", fg="white").pack(pady=10)
username_entry = tk.Entry(root, font=("Arial", 16))
username_entry.pack(pady=10, ipadx=50)
tk.Label(root, text="Password:", font=("Arial", 16), bg="#282c34", fg="white").pack(pady=10)
password_entry = tk.Entry(root, show="*", font=("Arial", 16))
password_entry.pack(pady=10, ipadx=50)

tk.Button(root, text="Login", font=("Arial", 16), bg="#61dafb", command=login).pack(pady=20)
tk.Button(root, text="Register", font=("Arial", 16), bg="#61dafb", command=register).pack(pady=10)

# Start the GUI event loop
root.mainloop()
