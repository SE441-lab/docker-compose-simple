import requests
import os
from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__, template_folder='templates', static_folder='static')

BOOK_SERVICE_HOST = os.environ.get('BOOK_SERVICE_HOST', 'localhost')
BOOK_SERVICE_URL = f'http://{BOOK_SERVICE_HOST}:3000/books'

@app.route('/', methods=['GET'])
def get_form():
    return render_template('form.html')

@app.route('/handleSubmit', methods=['POST'])
def submit_form():
    form_data = request.form
    book_data = {
        'title': form_data['title'],
        'author': form_data['author'],
        'isbn': form_data['isbn'],
    }
    requests.post(BOOK_SERVICE_URL, json=book_data)
    return redirect(url_for('get_books'))

@app.route('/books', methods=['GET'])
def get_books():
    return render_template('books.html')

@app.route('/api/books', methods=['GET'])
def api_get_books():
    response = requests.get(BOOK_SERVICE_URL)
    books = response.json()
    print(f"Received books from Node.js server: {books}")
    return jsonify(books)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)

# Developer: Ahoy, Captain DevOps! This Flask app is quite straightforward, but there's a catch:
#
# I typically run it with the Node.js API on my local machine, so I set the BOOK_SERVICE_HOST 
# environment variable to 'localhost'. But I'm just a programmer, and I wouldn't know the first 
# thing about setting it up in containers, the cloud, or any of those fancy environments.
#
# That's where you come in! I trust you to work your devops magic and ensure this app can talk 
# to the Node.js API, no matter where they're running. You'll need to set the BOOK_SERVICE_HOST 
# variable to whatever it needs to be for the app to find its way.
#
# I'll leave it in your capable hands, Captain DevOps. Make this app sail smoothly!
