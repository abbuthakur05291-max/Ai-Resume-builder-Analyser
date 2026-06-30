# Step-by-Step Installation Guide

## 1. Install Required Software

Install these tools:

- Python 3.11 or newer
- MySQL Server, optional
- MySQL Workbench or phpMyAdmin, optional
- Visual Studio Code
- Git, optional

## 2. Open the Project Folder

Open this folder in VS Code:

```text
ai resume builder and analyser
```

## 3. Create Virtual Environment

Open VS Code terminal in the project folder and run:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\activate
```

If Windows blocks activation, run PowerShell as administrator once and execute:

```powershell
Set-ExecutionPolicy RemoteSigned
```

## 4. Install Dependencies

```powershell
pip install -r requirements.txt
```

## 5. Run with Local SQLite

By default, the app uses a local SQLite database and creates the required tables automatically.

Run the project:

```powershell
flask --app app run
```

Open:

```text
http://127.0.0.1:5000
```

## 6. Optional MySQL Setup

Open MySQL command line or MySQL Workbench and run the script from `database.sql`.

Command line example:

```powershell
mysql -u root -p < database.sql
```

## 7. Configure Environment Variables for MySQL

Copy `.env.example` and rename the copy to `.env`.

Uncomment `DATABASE_URL` and update the database password:

```text
DATABASE_URL=mysql+pymysql://root:your_mysql_password@localhost/ai_resume_builder
```

## 8. Initialize Tables and Admin

```powershell
flask --app app init-db
```

This creates tables through SQLAlchemy and creates the admin account if it does not exist.

Default admin:

```text
Email: admin@resumeai.local
Password: admin123
```

## 9. Run the Project

```powershell
flask --app app run
```

Open:

```text
http://127.0.0.1:5000
```

## 10. Common Errors

### Access denied for MySQL user

Check the username and password in `.env`. If you do not need MySQL, remove or comment out `DATABASE_URL` and the app will use local SQLite.

### Unknown database

Run `database.sql` first, or create the database manually:

```sql
CREATE DATABASE ai_resume_builder;
```

### Module not found

Activate the virtual environment and reinstall dependencies:

```powershell
.\.venv\Scripts\activate
pip install -r requirements.txt
```
