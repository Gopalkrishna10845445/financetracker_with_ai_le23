-- Personal Finance Tracker - Database Schema (MySQL 8.0)
-- Open MySQL Workbench, connect to your server, and run this script.

CREATE DATABASE IF NOT EXISTS finance_tracker;
USE finance_tracker;

-- Disable foreign key checks for clean resets if re-running
SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS budgets;
DROP TABLE IF EXISTS transactions;
DROP TABLE IF EXISTS users;
SET FOREIGN_KEY_CHECKS = 1;

-- Users Table
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Transactions Table
CREATE TABLE transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    type ENUM('income', 'expense') NOT NULL,
    category VARCHAR(100) NOT NULL,
    date DATE NOT NULL,
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Budgets Table
CREATE TABLE budgets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    category VARCHAR(100) NOT NULL,
    monthly_limit DECIMAL(10, 2) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_user_category (user_id, category),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Initial Seed Data (Demo User & Sample Transactions)
INSERT INTO users (id, email, name, password_hash) 
VALUES (1, 'demo@financetracker.com', 'Alex Morgan', '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeg6Lruj3vjPGga31lW');

INSERT INTO budgets (user_id, category, monthly_limit) VALUES
(1, 'Food & Dining', 500.00),
(1, 'Housing & Utilities', 1500.00),
(1, 'Transportation', 300.00),
(1, 'Entertainment', 200.00),
(1, 'Shopping', 400.00);

INSERT INTO transactions (user_id, title, amount, type, category, date, notes) VALUES
(1, 'Tech Corp Salary', 4500.00, 'income', 'Salary', '2026-08-01', 'Monthly salary payload'),
(1, 'Apartment Rent', 1250.00, 'expense', 'Housing & Utilities', '2026-08-02', 'Monthly rent payment'),
(1, 'Whole Foods Grocery', 142.50, 'expense', 'Food & Dining', '2026-08-05', 'Weekly groceries'),
(1, 'Freelance Web Design', 850.00, 'income', 'Freelance', '2026-08-10', 'Landing page design project'),
(1, 'Gas Station', 45.00, 'expense', 'Transportation', '2026-08-12', 'Car fuel refuel'),
(1, 'Cinema & Popcorn', 28.50, 'expense', 'Entertainment', '2026-08-15', 'Movie night with friends'),
(1, 'Electric & Water Bill', 115.00, 'expense', 'Housing & Utilities', '2026-08-18', 'Utility bill'),
(1, 'New Headphones', 129.99, 'expense', 'Shopping', '2026-08-20', 'Noise cancelling headphones'),
(1, 'Dinner Restaurant', 68.40, 'expense', 'Food & Dining', '2026-08-22', 'Weekend dinner');
