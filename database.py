import sqlite3
from tkinter import *
from tkinter import filedialog
import os

root = Tk()

# File dialog to select files
def filedialogs(filetype):
    filetypes = []
    if filetype == "image":
        filetypes = (("PNG", "*.png"), ("JPEG", "*.jpeg"), ("JPG", "*.jpg"), ("All Files", "*.*"))
    elif filetype == "audio":
        filetypes = (("MP3", "*.mp3"), ("All Files", "*.*"))
    elif filetype == "text":
        filetypes = (("txt", "*.txt"), ("All Files", "*.*"))
    elif filetype == "video":
        filetypes = (("MP4", "*.mp4"), ("All Files", "*.*"))

    return filedialog.askopenfilenames(title=f"SELECT {filetype.upper()} FILE", filetypes=filetypes)

# Convert file into binary before inserting into database
def convert_file_into_binary(filename):
    with open(filename, 'rb') as file:
        file_data = file.read()
    return file_data

# Insert file into database
def insert_file(filetype):
    selected_files = filedialogs(filetype)
    if not selected_files:
        return  # If no file selected, return

    global selected_category
    selected_category = None

    # Create the respective table and insert the file into the database
    database = sqlite3.connect("File_data.db")
    cursor = database.cursor()

    for file in selected_files:
        file_data = convert_file_into_binary(file)
        filename = os.path.basename(file)  # Extracting file name
        if filetype == "image":
            if not selected_category:
                selected_category = input(f"Enter category for {filename}: ")
                if not selected_category:
                    print("Category cannot be empty.")
                    continue
            print("image is succesfullly added\n")
            cursor.execute("INSERT INTO Image(category, image_name, image) VALUES (?, ?, ?)", (selected_category, filename, sqlite3.Binary(file_data)))
        elif filetype == "audio":
            if not selected_category:
                selected_category = input(f"Enter category for {filename}: ")
                if not selected_category:
                    print("Category cannot be empty.")
                    continue 
            print("audio is succesfullly added\n")
            cursor.execute("INSERT INTO Audio(category, audio_name, audio) VALUES (?, ?, ?)", (selected_category, filename, sqlite3.Binary(file_data)))
        elif filetype == "text":
            if not selected_category:
                selected_category = input(f"Enter category for {filename}: ")
                if not selected_category:
                    print("Category cannot be empty.")
                    continue
            print("text is succesfullly added\n")
            cursor.execute("INSERT INTO Text(category, text_name, text) VALUES (?, ?, ?)", (selected_category, filename, sqlite3.Binary(file_data)))
        elif filetype == "video":
            if not selected_category:
                selected_category = input(f"Enter category for {filename}: ")
                if not selected_category:
                    print("Category cannot be empty.")
                    continue
            print("video is succesfullly added\n")
            cursor.execute("INSERT INTO Video(category, video_name, video) VALUES (?, ?, ?)", (selected_category, filename, sqlite3.Binary(file_data)))

    database.commit()
    database.close()

# Create database and tables if not exist
def create_database():
    database = sqlite3.connect("File_data.db")
    cursor = database.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS Image(id INTEGER PRIMARY KEY, category TEXT, image_name TEXT, image BLOB)")
    cursor.execute("CREATE TABLE IF NOT EXISTS Audio(id INTEGER PRIMARY KEY, category TEXT, audio_name TEXT, audio BLOB)")
    cursor.execute("CREATE TABLE IF NOT EXISTS Text(id INTEGER PRIMARY KEY, category TEXT, text_name TEXT, text BLOB)")
    cursor.execute("CREATE TABLE IF NOT EXISTS Video(id INTEGER PRIMARY KEY, category TEXT, video_name TEXT, video BLOB)")
    database.commit()
    database.close()

create_database()

# Delete file from database
def delete_file():

    filetype = input("Enter the filetype (image/audio/text/video): ")
    category = input("Enter the category: ")
    filename = input("Enter the filename to delete: ")

    database = sqlite3.connect("File_data.db")
    cursor = database.cursor()

    if filetype == "image":
        cursor.execute("SELECT * FROM Image WHERE category=? AND image_name=?", (category, filename))
    elif filetype == "audio":
        cursor.execute("SELECT * FROM Audio WHERE category=? AND audio_name=?", (category, filename))
    elif filetype == "text":
        cursor.execute("SELECT * FROM Text WHERE category=? AND text_name=?", (category, filename))
    elif filetype == "video":
        cursor.execute("SELECT * FROM Video WHERE category=? AND video_name=?", (category, filename))

    if cursor.fetchone():
        if filetype == "image":
            cursor.execute("DELETE FROM Image WHERE category=? AND image_name=?", (category, filename))
        elif filetype == "audio":
            cursor.execute("DELETE FROM Audio WHERE category=? AND audio_name=?", (category, filename))
        elif filetype == "text":
            cursor.execute("DELETE FROM Text WHERE category=? AND text_name=?", (category, filename))
        elif filetype == "video":
            cursor.execute("DELETE FROM Video WHERE category=? AND video_name=?", (category, filename))

        print("File deleted successfully.")
        database.commit()
    else:
        print("File not found in the database.")

    database.close()


# Buttons for selecting and saving files
select_image = Button(root, text="Select Image", command=lambda: insert_file("image"))
select_image.grid(row=0, column=0, pady=(50, 10), padx=100)

select_audio = Button(root, text="Select Audio", command=lambda: insert_file("audio"))
select_audio.grid(row=1, column=0, pady=10)

select_video = Button(root, text="Select Video", command=lambda: insert_file("video"))
select_video.grid(row=2, column=0, pady=10) 

select_text = Button(root, text="Select Text", command=lambda: insert_file("text"))
select_text.grid(row=3, column=0, pady=10)

# save_image = Button(root, text="Save", command=insert_file)
# save_image.grid(row=4, column=0)

# Button for deleting files
delete_button = Button(root, text="Delete File", command=lambda: delete_file())
delete_button.grid(row=5, column=0, pady=10)

root.mainloop()
