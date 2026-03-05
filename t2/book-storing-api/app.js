const express = require('express');
const bodyParser = require('body-parser');
const cors = require('cors');

const app = express();
app.use(bodyParser.json());
app.use(cors());

let books = [];

app.get('/books', (req, res) => {
  console.log('Received GET request for books');
  res.json(books);
});

app.post('/books', (req, res) => {
  const { title, author, isbn } = req.body;
  const id = Date.now().toString();
  const newBook = { id, title, author, isbn };
  books.push(newBook);
  console.log('Received POST request, added new book:', newBook);
  res.json(newBook);
});

const port = 3000;
app.listen(port, () => {
  console.log(`Book service is running on port ${port}`);
});


// Developer: Ahoy, Captain DevOps! To get this Node.js API up and running:
//
// First, install the dependencies listed in package.json:
//   npm install
//
// Then, start the API server with:
//   node app.js
//
// The dependencies in package.json are crucial for this API to function properly.
// Once they're installed, you can set sail with the Book API!
