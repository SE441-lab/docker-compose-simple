# Book Storing API
This is a Node.js API for managing book storage.

## Usage
To run the Book Storing API container, use the following Docker command:

```bash
docker run --name node-server --network my-network -p 3000:3000 <your-repo>/book-storing-api:1.0.0
```

## API Endpoints
- `GET /books`: Retrieves all books.
- `POST /books`: Creates a new book entry.

Make sure to provide the appropriate values for these environment variables when running the 2.0.0 container.

## Docker Image
The Docker image is built using the following Dockerfile:

```dockerfile
FROM node:14
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["node", "app.js"]
```

The image is based on the Node.js 14 base image and runs the `app.js` file when the container starts.

## Version Differences
**Version 1.0.0:**
- Stateless API without a backend database.
- Book submissions are stored in memory and not persisted.
- Suitable for testing and development purposes.


## Requirements
- Docker

## License
This project is licensed under the MIT License.
