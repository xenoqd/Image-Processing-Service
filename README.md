# Image-Processing-Service

Backend system for an image processing service using cloudinary

The service allows users to upload images,
perform various transformations,
and retrieve images in different formats

Project based on <https://roadmap.sh/projects/image-processing-service> challenge

---

## How to Run the Project

Requirements

- Python 3.8

- pip

- virtualenv

- Redis

---

### 1. Clone the repository

```bash
https://github.com/xenoqd/Image-Processing-Service.git
```

### 2. Create and activate a virtual environment

Windows

```bash
python -m venv venv
```

Linux / macOS

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run development server

```bash
fastapi dev main.py
```

---

## Environment Variables

```env
POSTGRES_DB=
POSTGRES_USER=
POSTGRES_PASSWORD=
DB_HOST=localhost
DB_PORT=5432

SECRET_KEY=
REFRESH_SECRET_KEY=

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=60
REFRESH_TOKEN_EXPIRE_DAYS=7

CLOUD_NAME=
CLOUD_API_KEY=
CLOUD_API_KEY_SECRET=
```

---

## API Endpoints

Register

Endpoint: POST /register

Description: Create a new user in database

Request Body:

```json
{
  "username": "user",
  "password": "strongpassword"
}
```

Response body:

```json
{
  "id": "fc15b22d-08d2-4ad3-a000-0864793f2bd8",
  "username": "user"
}
```

---

Login

Endpoint: POST /login

Description: Login to an existing account

Request Body:

```json
{
  "username": "user",
  "password": "strongpassword"
}
```

Response body:

```json
{
  "id": "fc15b22d-08d2-4ad3-a000-0864793f2bd8",
  "username": "user"
}
```

---

Upload Image

Endpoint: POST /images

Description: Uploads a new image for the authenticated user.

Request Body:

```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/images/' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'file=@2fd55a36e74f81da70bd5c525ab906cc.jpg;type=image/jpeg'
```

Response body:

```json
{
  "parent_id": null,
  "user_id": "fc15b22d-08d2-4ad3-a000-0864793f2bd8",
  "original_filename": "2fd55a36e74f81da70bd5c525ab906cc.jpg",
  "format": "jpeg",
  "height": 1000,
  "created_at": "2026-02-01T10:02:54.993419",
  "storage_path": "https://res.cloudinary.com/dzfhkidsy/image/upload/v1769940173/my_images/csmg9liujddunqu2pcf21.jpg",
  "id": "5028236a-180d-4857-9f65-feefc987c672",
  "width": 1000,
  "size_bytes": 123051
}
```

---

Transform Image

Endpoint: POST /images/{image_id}/transform

Description: Applies one or more transformations to an existing image.

Request Body:

```json
{
  "resize": {
    "width": 1000,
    "height": 1000
  },
  "rotate": 0,
  "format": "string",
  "filters": {
    "grayscale": false,
    "sepia": false
  }
}
```

Response body:

```json
{
  "image_id": "5028236a-180d-4857-9f65-feefc987c672",
  "original_url": "https://res.cloudinary.com/dzfhkidsy/image/upload/v1769940173/my_images/csmg9liujddnquu2pcf21.jpg",
  "transformed_url": "https://res.cloudinary.com/dzfhkidsy/image/upload/c_fill,h_1000,w_1000/v1/my_images/csmg9liujddnquu2pcf21"
}
```

---

Retrieve Image metadata

Endpoint: GET /images/retrieve

Description: Returns metadata of a specific image

Query Parameter:

image_id

Response body:

```json
{
  "id": "ecf500a1-6bda-4bae-ad92-8b519a8ae869",
  "url": "https://res.cloudinary.com/dzfhkidsy/image/upload/v1769337078/my_images/e8ajpswviuy9zrmhne5px.jpg",
  "width": 1000,
  "height": 1000,
  "format": "jpeg",
  "size_bytes": 123051,
  "created_at": "2026-01-25T10:31:19.819455"
}
```

---

List user Images

Endpoint: GET /images

Description: Returns list of images uploaded by the user

Query Parameters:

page: 1

limit: 10

```json
{
  "page": 1,
  "limit": 10,
  "total": 1,
  "items": [
    {
      "parent_id": null,
      "user_id": "edefba74-d1d0-40ef-8e33-320ed1b6856f",
      "original_filename": "images.jpg",
      "format": "jpeg",
      "height": 183,
      "created_at": "2026-02-02T13:37:54.596308",
      "id": "f8825d0b-9f2d-4577-94d0-f68f2f07f727",
      "storage_path": "https://res.cloudinary.com/dzfhkidsy/image/upload/v1770039474/my_images/df1idwcr22ccnkcr4yovr.jpg",
      "width": 275,
      "size_bytes": 9147
    }
  ]
}
```
