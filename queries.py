import sqlite3
from PIL import Image
import os 
import shutil
shutil.rmtree("output")
# Function to execute queries
def execute_query(query, params=None):
    connection = sqlite3.connect("File_data.db")
    cursor = connection.cursor()
    if params:
        cursor.execute(query, params)
    else:
        cursor.execute(query)
    rows = cursor.fetchall()
    connection.close()
    return rows

# Query to retrieve images by category
def get_images_by_category(category):
    query = "SELECT * FROM Image WHERE category = ?"
    return execute_query(query, (category,))

# Query to retrieve audio by category
def get_audio_by_category(category):
    query = "SELECT * FROM Audio WHERE category = ?"
    return execute_query(query, (category,))

# Query to retrieve video by category
def get_video_by_category(category):
    query = "SELECT * FROM Video WHERE category = ?"
    return execute_query(query, (category,))

# Query to retrieve text by category
def get_text_by_category(category):
    query = "SELECT * FROM Text WHERE category = ?"
    return execute_query(query, (category,))

# Function to save images to files in output folder
def save_images_to_files(images):
    for image_data in images:
        image_name, image_content = image_data[2], image_data[3]
        output_path = f"output/{image_name}"
        if os.path.exists(output_path):
            os.remove(output_path)  # Remove existing file
        with open(output_path, 'wb') as file:
            file.write(image_content)

# Function to save audio to files in output folder
def save_audio_to_files(audio):
    for audio_data in audio:
        audio_name, audio_content = audio_data[2], audio_data[3]
        output_path = f"output/{audio_name}"
        if os.path.exists(output_path):
            os.remove(output_path)  # Remove existing file
        with open(output_path, 'wb') as file:
            file.write(audio_content)

# Function to save video to files in output folder
def save_video_to_files(video):
    for video_data in video:
        video_name, video_content = video_data[2], video_data[3]
        output_path = f"output/{video_name}"
        if os.path.exists(output_path):
            os.remove(output_path)  # Remove existing file
        with open(output_path, 'wb') as file:
            file.write(video_content)

# Function to save text to files in output folder
# Function to save text to files in output folder
def save_text_to_files(text):
    for text_data in text:
        text_name, text_content = text_data[2], text_data[3]
        output_path = f"output/{text_name}.txt"
        if os.path.exists(output_path):
            os.remove(output_path)  # Remove existing file
        with open(output_path, 'wb') as file:
            file.write(text_content)


# Create output folder if it doesn't exist
if not os.path.exists("output"):
    os.makedirs("output")

# Example usage
category1 = "rab" 
category2 = "love" 
category3 = "drama" 
category4 = "essay"

images = get_images_by_category(category1)
audio = get_audio_by_category(category2)
video = get_video_by_category(category3)
text = get_text_by_category(category4)

# Save files to output folder
save_images_to_files(images)
save_audio_to_files(audio)
save_video_to_files(video)
save_text_to_files(text) 


print("output of queries is in folder output")