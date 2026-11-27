# Online Medical Store Management System

A comprehensive web-based Medical Store Management System developed using **Python, Django, and MySQL** to simplify and streamline pharmacy operations. The application provides an integrated platform for managing medicines, inventory, customers, suppliers, purchases, and sales.

The system aims to improve operational efficiency, maintain organized records, and simplify day-to-day medical store management through a centralized web application.

## Project Overview

The Online Medical Store Management System is designed to digitize essential pharmacy management activities. It provides a structured environment for maintaining medicine information, monitoring stock, managing customer records, handling supplier details, and recording purchase and sales transactions.

## Key Features

- **Dashboard Management:** Centralized dashboard for accessing important medical store operations.
- **Medicine Management:** Add, update, view, and organize medicine information.
- **Inventory Management:** Maintain medicine stock records and support inventory tracking.
- **Customer Management:** Manage customer information and records.
- **Supplier Management:** Maintain supplier-related information.
- **Purchase Management:** Record and manage medicine purchases.
- **Sales Management:** Maintain sales transactions and related records.
- **Database Integration:** MySQL database for structured data storage.
- **Web-Based Interface:** Access application functionality through a browser.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Django |
| Database | MySQL |
| Frontend | HTML5, CSS3, JavaScript |
| Database Connectivity | PyMySQL |
| Image Processing | Pillow |
| Development Environment | Visual Studio Code |
| Version Control | Git and GitHub |

## Project Structure

```text
OnlineMedicalStore/
│
├── accounts/
├── config/
├── customers/
├── dashboard/
├── medicines/
├── purchases/
├── sales/
├── suppliers/
│
├── static/
│   ├── css/
│   └── js/
│
├── templates/
├── manage.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/RoshniN0831/Online-Medical-Store-Management-System.git
```

### 2. Navigate to the Project Directory

```bash
cd Online-Medical-Store-Management-System
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL Database

- Install and start MySQL Server.
- Create a database for the application.
- Configure your database credentials using the environment variables.

Create a `.env` file in the project root using `.env.example` as a reference.

```env
DB_NAME=your_database_name
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
```

Use your own MySQL database credentials.

### 7. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create a Superuser

```bash
python manage.py createsuperuser
```

### 9. Run the Development Server

```bash
python manage.py runserver
```

Open the following address in your browser:

```text
http://127.0.0.1:8000/
```

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing web applications using Python and Django.
- Integrating Django applications with MySQL.
- Implementing database operations and CRUD functionality.
- Organizing applications using Django's modular architecture.
- Managing inventory-related data and transactions.
- Using Git and GitHub for source code management.

## Future Enhancements

- Advanced inventory analytics and reporting.
- Medicine expiry date notifications.
- Automated low-stock alerts.
- Enhanced sales and purchase reports.
- Improved security and user access management.

## Author

**Roshni Nagarji**

Master of Computer Applications (MCA)

GitHub: [RoshniN0831](https://github.com/RoshniN0831)

---

*Developed as an academic project to demonstrate practical skills in full-stack web application development and database management.*