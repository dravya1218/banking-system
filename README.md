# CLI Banking System

A command-line banking system built with Python using OOP, JSON persistence, modular architecture, and transaction management.

---

## Features

- Create account
- Deposit money
- Withdraw money
- Transfer money
- Transaction history
- Transaction filtering
- Account statements
- JSON data persistence
- Input validation and retry workflows

---

## Concepts Practiced

- Object-Oriented Programming (OOP)
- JSON serialization/deserialization
- Modular project architecture
- File handling
- Workflow design
- Input validation
- Transaction consistency
- List comprehensions
- Generator expressions

---

## Project Structure

- main.py → application entry point
- models.py → Account and Transaction classes
- logic.py → business logic
- input_handlers.py → input workflows and validation
- output.py → formatted printing
- file_handler.py → JSON persistence

---

## How to Run

Run:

python main.py

---

## Challenges Faced

- Circular imports
- JSON reconstruction into objects
- Preventing inconsistent transfer states
- Designing retry workflows
- Transaction synchronization during transfers