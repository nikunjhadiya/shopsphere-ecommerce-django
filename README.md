# ShopSphere – Modern E-Commerce Web Application

ShopSphere is a production-inspired e-commerce web application developed using **Python** and **Django**. It provides a complete online shopping experience with secure authentication, product browsing, shopping cart management, checkout, address management, order tracking, and responsive user interfaces.

Designed with clean architecture and scalable development practices, this project demonstrates real-world backend and frontend integration using Django.

---

## Project Preview

## Home Page

![Home Page](screenshots/home.png)

---

## Shopping Cart

![Shopping Cart](screenshots/cart.png)

---

## Checkout

![Checkout](screenshots/checkout.png)

---

## Address Management

![Address](screenshots/address.png)

---

## My Orders

![Orders](screenshots/orders.png)

---

## User Profile

![Profile](screenshots/profile.png)

---

## Login Page

![Login](screenshots/login.png)

---

## Register Page

![Register](screenshots/register.png)
---

# Features

## Authentication

- User Registration
- User Login & Logout
- Forgot Password
- Password Reset via Email
- Change Password
- Profile Management
- Profile Picture Upload

---

## Product Management

- Browse Products
- Product Details Page
- Search Products
- Category Filtering
- Responsive Product Cards

---

## Shopping Cart

- Add to Cart
- Update Product Quantity
- Remove Products
- Buy Now Option
- Cart Total Calculation

---

## Address Management

- Add New Address
- Update Address
- Delete Address
- Default Address Selection
- Maximum 5 Saved Addresses

---

## Checkout

- Select Delivery Address
- Order Summary
- Place Order
- Stock Management
- Secure Order Processing

---

## Order Management

- View Order History
- Order Details
- Delivery Address
- Order Status
- Purchase Summary

---

## User Interface

- Modern Responsive Design
- Professional Authentication Pages
- Clean Product Layout
- Mobile-Friendly Design
- Amazon-Inspired Shopping Experience
- Fully Responsive Navigation

---

# Tech Stack

## Backend

- Python
- Django
- Django ORM

## Frontend

- HTML5
- CSS3
- JavaScript
- Bootstrap

## Database

- SQLite (Development)
- MySQL (Supported)

## Other Tools

- Django Authentication
- Django Messages Framework
- Pillow (Image Upload)
- Git & GitHub

---

# Project Structure

```text
ShopSphere/
│
├── accounts/
├── base/
├── cart/
├── orders/
├── media/
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│
├── manage.py
├── requirements.txt
├── db.sqlite3
└── README.md
```

---

# Installation Guide

## 1. Clone Repository

```bash
git clone https://github.com/nikunjhadiya/shopsphere-ecommerce-django.git
```

---

## 2. Open Project

```bash
cd shopsphere-ecommerce-django
```

---

## 3. Create Virtual Environment

```bash
python -m venv env
```

---

## 4. Activate Virtual Environment

### Windows

```bash
env\Scripts\activate
```

### Linux / macOS

```bash
source env/bin/activate
```

---

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 6. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 7. Create Superuser

```bash
python manage.py createsuperuser
```

---

## 8. Run Development Server

```bash
python manage.py runserver
```

---

## 9. Open in Browser

```text
http://127.0.0.1:8000/
```

---

# Screenshots

Create a folder named:

```text
screenshots/
```

Add screenshots such as:

```text
home.png
login.png
register.png
product.png
cart.png
checkout.png
orders.png
profile.png
address.png
```

---

# Future Enhancements

- Wishlist
- Product Reviews & Ratings
- Razorpay / Stripe Payment Gateway
- Coupon & Discount System
- Invoice PDF Generation
- Email Notifications
- Admin Dashboard Analytics
- Order Tracking Notifications
- Recently Viewed Products
- Progressive Web App (PWA)

---

# Learning Outcomes

This project demonstrates practical experience with:

- Django Authentication
- CRUD Operations
- Django ORM
- Form Validation
- Session Management
- Image Upload
- Shopping Cart Logic
- Order Processing
- Responsive UI Development
- Git & GitHub Workflow

---

# Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new feature branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

# License

This project is licensed under the **MIT License**.

---

# Developer

## Nikunj Hadiya

**Python Backend Developer | Django Developer | Full Stack Developer**

📧 Email  
**ahirnikunj1122@gmail.com**

🔗 LinkedIn  
https://www.linkedin.com/in/nikunjhadiya

🌐 Portfolio  
https://nikunjhadiya.netlify.app/

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates future improvements.

---