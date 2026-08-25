# 💳 Finora — Personal Finance Tracker & AI Advisor

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0+-D71F0E?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue.style=for-the-badge)

A full-stack, enterprise-grade Personal Finance Web Application built with **FastAPI**, **SQLAlchemy ORM**, **MySQL 8.0** (with automatic SQLite fallback), and a modern glassmorphic dashboard featuring **Chart.js** analytics and a **Smart AI Financial Advisor**.

---

## 🌟 Key Features

- 🧠 **AI Financial Advisor:** Evaluates monthly savings rates, top spending categories, and budget limits to generate real-time financial health scores and actionable advice.
- 📊 **Interactive Analytics:** Real-time cash flow bar charts and category expense doughnut charts powered by Chart.js.
- 🎯 **Category Budget Limits:** Set monthly spending limits per category with visual alert progress bars (Green $<80\%$, Amber $80-99\%$, Red Exceeded $\ge 100\%$).
- 💸 **Transaction Manager:** Complete CRUD operations with search indexing and category/type filtering.
- 👤 **Profile Database Persistence:** User account profile details (`name`, `email`) persisted directly in the relational database.
- 💱 **Multi-Currency & Export:** Dynamic currency switching (`$ USD`, `€ EUR`, `£ GBP`, `₹ INR`, `¥ JPY`) and 1-click **CSV/JSON data export**.
- 🗄️ **Dual Database Resilience:** Primary engine connects to MySQL 8.0; gracefully falls back to local SQLite if MySQL is offline.

---

## 🏗️ System Architecture

```text
┌────────────────────────────────────────────────────────┐
│               Frontend Dashboard (SPA)                 │
│         (HTML5, Glassmorphism CSS, Chart.js)           │
└──────────────────────────┬─────────────────────────────┘
                           │ HTTP REST Requests
                           ▼
┌────────────────────────────────────────────────────────┐
│               FastAPI Application Server               │
│      (Pydantic Validation, CORS, Static Mounting)      │
└──────────────────────────┬─────────────────────────────┘
                           │ ORM Queries
                           ▼
┌────────────────────────────────────────────────────────┐
│                  SQLAlchemy Engine                     │
│    (Auto-Switching: MySQL 8.0 ↔ SQLite Fallback)       │
└──────────────────────────┬─────────────────────────────┘
                           │ Relational Persistence
                           ▼
┌────────────────────────────────────────────────────────┐
│     MySQL Workbench 8.0 CE / SQLite Database           │
│         Tables: users | transactions | budgets          │
└────────────────────────────────────────────────────────┘
```

---

## 📡 REST API Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/summary` | Fetch dashboard metric totals, category percentages, and budget status |
| `GET` | `/api/insights/ai-advisor` | Generate AI health score ($0-100$) and smart recommendations |
| `GET` | `/api/transactions` | Query transactions with search keyword & type filter |
| `POST` | `/api/transactions` | Create a new income or expense transaction |
| `DELETE` | `/api/transactions/{id}` | Remove a transaction record by ID |
| `GET` | `/api/budgets` | List monthly category budget limits with spending percentages |
| `POST` | `/api/budgets` | Set or update a monthly category spending limit |
| `GET` | `/api/users/profile` | Retrieve active user account profile from DB |
| `PUT` | `/api/users/profile` | Update user account name and email in DB |
| `DELETE` | `/api/database/reset` | Clear all transactions and budgets for testing |

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure Python 3.12+ is installed on your machine.

### 2. Installation
Clone the repository and install dependencies:
```bash
git clone https://github.com/your-username/financetracker.git
cd financetracker
pip install -r requirements.txt
```

### 3. Launching the Server
Double-click `start_app.bat` on Windows, or run:
```bash
python -m uvicorn backend.main:app --port 8000
```

### 4. Accessing the Application
- **Web Dashboard:** `http://127.0.0.1:8000`
- **Interactive Swagger API Docs:** `http://127.0.0.1:8000/docs`

---

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.
