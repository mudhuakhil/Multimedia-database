import numpy as np
import pandas as pd
from tqdm import tqdm
from PIL import Image, ImageTk
from random import random
import tkinter as tk
from tkinter import filedialog
import os

from Model.rtree import index as rtee_index
from image_viewer import ImageViewer

from Model.featureExtractor import FeatureExtractor

import sqlite3
import os

# Create directory if it doesn't exist
extracted_images_dir = "extracted_images"
if not os.path.exists(extracted_images_dir):
    os.makedirs(extracted_images_dir)

# Connect to the database
database = sqlite3.connect("File_data.db")
cursor = database.cursor()

# Retrieve image data from the database including all columns
cursor.execute("SELECT * FROM Image")
images = cursor.fetchall()

# Iterate through each image and write to file
for row in images:
    filename = row[2]  # Assuming filename is in the third column (index 2)
    image_data = row[3]  # Assuming image data is in the fourth column (index 3)

    # Write image data to file
    image_path = os.path.join(extracted_images_dir, filename)
    with open(image_path, 'wb') as file:
        file.write(image_data)

# Close database connection
database.close()


import csv

# Connect to the database
database = sqlite3.connect("File_data.db")
cursor = database.cursor()

# Retrieve image data from the database including all columns
cursor.execute("SELECT image_name FROM Image")
images = cursor.fetchall()

# Write image data to CSV file
with open("mapping.csv", "w", newline="") as csvfile:
    fieldnames = ['','filename', 'index']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    # Write header
    writer.writeheader()

    # Write image data
    for index, row in enumerate(images):
        filename = row[0]  # Assuming filename is in the first column
        writer.writerow({'': index, 'filename': filename, 'index': index})

# Close database connection
database.close()

print("CSV file created successfully.")

# import numpy as np
# from keras.applications.resnet50 import ResNet50, preprocess_input
# from keras.preprocessing import image
# from keras.models import Model
# import os

# # Function to extract features from an image using ResNet50
# def extract_features(img_path):
#     # Load pre-trained ResNet50 model
#     base_model = ResNet50(weights='imagenet')
#     # Remove the classification layer
#     model = Model(inputs=base_model.input, outputs=base_model.layers[-2].output)
#     # Load and preprocess the image
#     img = image.load_img(img_path, target_size=(224, 224))
#     img_array = image.img_to_array(img)
#     img_array = np.expand_dims(img_array, axis=0)
#     img_array = preprocess_input(img_array)
#     # Extract features
#     features = model.predict(img_array)
#     return features

# # Directory containing the images
# images_dir = "extracted_images"

# # List to store feature vectors
# features_list = []

# # Extract features from each image and store in the list
# for filename in os.listdir(images_dir):
#     img_path = os.path.join(images_dir, filename)
#     if os.path.isfile(img_path):
#         features = extract_features(img_path)
#         features_list.append(features)

# # Convert the list of feature vectors to a numpy array
# features_array = np.vstack(features_list)

# # Save the features array to features.npy
# np.save("features.npy", features_array)

# print("Features saved to features.npy")


# Constants
IMAGES_DIR = 'extracted_images'

#load the data
points = np.load('features.npy')
img_files = pd.read_csv('mapping.csv')
insert_count = 100

print("Shape of points:", points.shape)
dim = points.shape[1]  # Assuming the second dimension corresponds to the features
print(f'Dimension: {dim}')

p = rtee_index.Property()
p.dimension = dim


# Create the rtree index for dim-dimensional data
idx = rtee_index.Index(properties=p)

insert_count = min(insert_count, points.shape[0])

# Insert some points into the index
for i in tqdm(range(insert_count)):
    idx.insert(i, tuple(points[i]))


    
match_count = 4
def get_matched_images(query_vector):
    # Query the nearest neighbors using the feature vector as coordinates
    nearest = list(idx.nearest(query_vector, match_count))
    matched_imgs = []
    for i in range(match_count):
        matched_imgs.append(IMAGES_DIR + img_files.iloc[nearest[i]]['filename'])
    return matched_imgs

    
# initialise the feature extractor
obj = FeatureExtractor()


    
# # Find the M nearest point to a given point
M = 4
while True:
    file_path = input('Enter an image File path: ')
    if file_path=='exit': 
        print("Bye!")
        break

    img = Image.open(file_path)
    img_features = obj.extract_features(np.array(img))
    
    
    print("Query image: ", file_path)
    matched_imgs = get_matched_images(img_features)
    
    print("Matched images: ", matched_imgs)
    

    ImageViewer(file_path, matched_imgs)
        
        
    print("\n")
