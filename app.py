from flask import Flask, render_template, request
import pickle
import numpy as np
import pandas as pd
import os

print(pd.__version__)

# Base path of project
base_path = r"C:\Users\ASUS\OneDrive\Desktop\NSS 619 (2)\college\maths\Projects\Book_recommendation"

# Load pickle files
popular_df = pickle.load(open(os.path.join(base_path, "popular.pkl"), "rb"))
pt = pickle.load(open(os.path.join(base_path, "pt.pkl"), "rb"))
books = pickle.load(open(os.path.join(base_path, "books.pkl"), "rb"))
similarity_scores = pickle.load(open(os.path.join(base_path, "similarity_scores.pkl"), "rb"))

# Initialize Flask app
app = Flask(__name__)

# Home page
@app.route('/')
def index():
    return render_template(
        'index.html',
        book_name=list(popular_df['Book-Title'].values),
        author=list(popular_df['Book-Author'].values),
        image=list(popular_df['Image-URL-M'].values),
        votes=list(popular_df['num_ratings'].values),
        rating=list(popular_df['avg_ratings'].values)
    )

# Recommendation page
@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')

# Recommendation logic
@app.route('/recommend_books', methods=['POST'])
def recommend():
    user_input = request.form.get('user_input')

    # check if book exists
    if user_input not in pt.index:
        return render_template('recommend.html', data=[])

    index = np.where(pt.index == user_input)[0][0]

    similar_items = sorted(
        list(enumerate(similarity_scores[index])),
        key=lambda x: x[1],
        reverse=True
    )[1:5]

    data = []

    for i in similar_items:
        temp_df = books[books['Book-Title'] == pt.index[i[0]]].drop_duplicates('Book-Title')

        item = [
            temp_df['Book-Title'].values[0],
            temp_df['Book-Author'].values[0],
            temp_df['Image-URL-M'].values[0]
        ]

        data.append(item)

    return render_template('recommend.html', data=data)


# Run Flask app
if __name__ == '__main__':
    print("Starting Flask App...")
    app.run(debug=True, port=5000)