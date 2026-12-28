# Furni – Online Furniture Shopping Website

Furni is a Django-based Furniture Shopping Web Application designed to provide users with a convenient online furniture shopping experience. It allows customers to explore furniture products, view product details, and browse different furniture categories through a user-friendly interface.

## Features

- **Product Browsing:** Explore a collection of furniture products.
- **Category Management:** Browse furniture products by different categories.
- **Product Details:** View product descriptions, images, and pricing information.
- **Product Search:** Find furniture products easily.
- **Shopping Cart:** Add and manage selected furniture products.
- **User Authentication:** User registration and login functionality (if implemented).
- **Order Management:** Manage customer orders (if implemented).
- **Admin Management:** Manage furniture products and categories through the backend (if implemented).
- **Responsive Design:** User-friendly interface for a smooth browsing experience.

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML5, CSS3, Bootstrap
- **Database:** Update according to your actual project database.

## Project Structure

```text
Furni/
├── manage.py
├── requirements.txt
├── myproject/             # Main Django project settings
├── myapp/                 # Application models, views and URLs
├── templates/             # HTML templates
├── static/                # CSS, images and other static files
└── media/                 # Uploaded product images (if used)
```

*Note: Update folder and app names according to your actual project structure.*

## Screenshots

Add your actual project screenshots inside the `screenshots/` folder.

- **Home Page:** `![Home Page](screenshots/home.png)`
- **Furniture Collection:** `![Furniture Collection](screenshots/products.png)`
- **Product Details:** `![Product Details](screenshots/product-details.png)`
- **Shopping Cart:** `![Shopping Cart](screenshots/cart.png)`

## Installation Guide

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/furni-management-system.git
cd furni-management-system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Database

Configure your database settings in Django's `settings.py` according to your project setup.

### 5. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

`http://127.0.0.1:8000/`

## Known Limitations

- The application is currently configured for local development.
- Product availability depends on the data stored in the database.
- Production deployment requires proper server and database configuration.

## Future Roadmap

- Integrate secure online payment functionality.
- Add product reviews and ratings.
- Implement wishlist functionality.
- Add advanced product filters and sorting.
- Improve order tracking and management.
- Deploy the application to a production server.

