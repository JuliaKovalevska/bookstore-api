# Bookstore API

## Description
This project is a simple Bookstore web application.  
Users can browse books, search by title or author, filter by publisher and genre, and sort results.  
Authenticated users can manage their profile, add books to the cart, and place orders.  
Admins can manage (create, update, delete) books, authors, and publishers.

---

## API Endpoints

### Authentication

#### POST /auth/register
**Description: Register a new user.**

**Request Body:**
```json
{
  "username": "anna",
  "email": "anna@example.com",
  "password": "mypassword123"
}
```
**Response 201 Created:**
```json
{
  "id": 1,
  "username": "anna",
  "email": "anna@example.com"
}
```
**Response 400 Bad Request:**
```json
{
  "error": "Email already exists"
}
```
### POST /auth/login
**Description: Login and get authentication token.**

**Request Body:**
```json
{
  "email": "anna@example.com",
  "password": "mypassword123"
}
```
**Response 200 OK:**
```json
{
  "token": "jwt_example_token"
}
```
**Response 401 Unauthorized:**
```json
{
  "error": "Invalid email or password"
}
```
### Books

### GET /books

**Description: Get list of books (supports search, filters, sort).**

**Query Parameters (optional):**

| Parameter  | Type    | Description                          |
|------------|---------|--------------------------------------|
| title      | string  | Search by book title                 |
| author     | string  | Search by author name                |
| publisher  | integer | Filter by publisher ID               |
| genre      | string  | Filter by genre                      |
| sort       | string  | Sort by "price_asc", "price_desc", "popularity" |
**Response 200 OK:**
```json
[
  {
    "id": 1,
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "price": 10.99,
    "publisher": "Penguin",
    "genre": "Classic"
  }
]
```
### GET /books/{id}
**Description: Get details of a single book by ID.**
**Response 200 OK:**
```json
{
  "id": 1,
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "price": 10.99,
  "publisher": "Penguin",
  "genre": "Classic",
  "description": "A novel set in the 1920s...",
  "pages": 200,
  "year": 1925
}
```
**Response 404 Not Found:**
```json
{
  "error": "Book not found"
}
```
### POST /books (admin only)
**Description: Create a new book.**
**Request Body:**
```json
{
  "title": "New Adventure",
  "author_id": 3,
  "publisher_id": 2,
  "genre": "Adventure",
  "price": 15.50
}
```
**Response 201 Created:**
```json
{
  "id": 5,
  "title": "New Adventure",
  "author_id": 3,
  "publisher_id": 2,
  "genre": "Adventure",
  "price": 15.50
}
```
**Response 403 Forbidden:**
```json
{
  "error": "You do not have permission to create books"
}
```
**Response 400 Bad Request:**
```json
{
  "error": "Missing required fields"
}
```
### PUT /books/{id} (admin only)
**Description: Update an existing book.**
**Request Body:**
```json
{
  "price": 12.99
}
```
**Response 200 OK:**
```json
{
  "id": 1,
  "title": "The Great Gatsby",
  "author": "F. Scott Fitzgerald",
  "price": 12.99,
  "publisher": "Penguin",
  "genre": "Classic"
}
```
**Response 403 Forbidden:**
```json
{
  "error": "You do not have permission to update books"
}
```
**Response 404 Not Found:**
```json
{
  "error": "Book not found"
}
```
### DELETE /books/{id} (admin only)
**Description: Delete a book.**
**Response 200 OK:**
```json
{
  "message": "Book deleted successfully"
}
```
**Response 403 Forbidden:**
```json
{
  "error": "You do not have permission to delete books"
}
```
**Response 404 Not Found:**
```json
{
  "error": "Book not found"
}
```
### Authors
### GET /authors
**Description: Get list of authors.**
**Response 200 OK:**
```json
[
  {
    "id": 1,
    "name": "F. Scott Fitzgerald"
  }
]
```
### GET /authors/{id}
**Description: Get details of an author and their books.**
**Response 200 OK:**
```json
[
  {
  "id": 1,
  "name": "F. Scott Fitzgerald"
  }
]
```
**Response 404 Not Found:**
```json
{
  "error": "Author not found"
}
```
### Publishers
### GET /publishers
**Description: Get list of publishers.**
**Response 200 OK:**
```json
[
  {
    "id": 1,
    "name": "Penguin"
  }
]
```
### GET /publishers/{id}
**Description: Get details of a publisher and their books.**
**Response 200 OK:**
```json
{
  "id": 1,
  "name": "Penguin",
  "books": [
    {
      "id": 1,
      "title": "The Great Gatsby"
    }
  ]
}
```
**Response 404 Not Found:**
```json
{
  "error": "Publisher not found"
}
```
### Cart (authenticated users)
### GET /cart
**Description: Get current user’s cart.**
**Response 200 OK:**
```json
{
  {
  "items": [
    {
      "id": 1,
      "book_id": 2,
      "quantity": 2
    }
  ],
  "total": 17.98
}
}
```
### POST /cart/items
**Description: Add book to cart.**
**Request Body:**
```json
{
  "book_id": 2,
  "quantity": 1
}
```
**Response 201 Created:**
```json
{
  "id": 1,
  "book_id": 2,
  "quantity": 1
}
```
**Response 404 Not Found:**
```json
{
  "error": "Book not found"
}
```
### PUT /cart/items/{id}
**Description: Update quantity of a cart item.**
**Request Body:**
```json
{
  "quantity": 3
}
```
**Response 200 OK:**
```json
{
  "id": 1,
  "book_id": 2,
  "quantity": 3
}
```
**Response 404 Not Found:**
```json
{
  "error": "Cart item not found"
}
```
### DELETE /cart/items/{id}
**Description: Remove item from cart.**
**Response 200 OK:**
```json
{
  "message": "Item removed from cart"
}
```
**Response 404 Not Found:**
```json
{
  "error": "Cart item not found"
}
```
### POST /cart/checkout
**Description: Checkout cart and create an order.**
**Response 201 Created:**
```json
{
  "order_id": 10,
  "status": "created",
  "total": 25.99
}
```
### Orders (authenticated users)
### GET /orders
**Description: Get list of user’s orders.**
**Response 200 OK:**
```json
[
  {
    "id": 1,
    "status": "completed",
    "total": 19.99,
    "created_at": "2025-09-25"
  }
]
```
### GET /orders/{id}
**Description: Get details of a specific order.**
**Response 200 OK:**
```json
{
  "id": 1,
  "status": "completed",
  "total": 19.99,
  "created_at": "2025-09-25",
  "items": [
  {
    "id": 1,
    "book_id": 2,
    "quantity": 2
  }
]
  
}
```
**Response 404 Not Found:**
```json
{
  "error": "Order not found"
}
```
# Authentication Endpoints
Register a new user
Endpoint: POST /api/auth/register/

Description: Creates a new user account.

**Request Body:**
```json
{
  "username": "newuser",
  "email": "user@example.com",
  "password": "password",
  "password2": "reply password",
  "first_name": "Juli",
  "last_name": "Kovalevska"
}
```
**Success Response (201 Created): User details.**
**Error Response (400 Bad Request): Validation errors.**

**Login and obtain JWT tokens**
**Endpoint: `POST /api/token/`**
Description: Authenticates a user and returns access/refresh tokens.

**Request Body:**
```json
{
  "username": "newuser",
  "password": "password"
}
```
**Success Response (200 OK): {"refresh": "...", "access": "..."}**

**Error Response (401 Unauthorized): Invalid credentials.**

## Running Tests
**To run the tests for this project:**

**Activate the virtual environment: `source .venv/bin/activate`**

**Run the tests: `python3 manage.py test`**

## To run tests and generate a coverage report:
`coverage run manage.py test
coverage report`


## Database Schema

The database schema should include the following tables:

- **Users**  
- **Books**  
- **Authors**  
- **Publishers**  
- **Cart**  
- **Orders**  
- **Order Items**  

### Relationships

- **Books**  
  - Each book belongs to an **Author**  
  - Each book belongs to a **Publisher**  

- **Orders**  
  - Each order belongs to a **User**  
  - Each order contains multiple **Order Items**  

- **Cart**  
  - Each cart belongs to a **User**  
  - Each cart contains multiple **Cart Items**