# SOLID Principles

This repository contains Python implementations and examples of the SOLID principles, a set of five design principles intended to make software designs more understandable, flexible, and maintainable.

## SOLID Principles Overview

SOLID is an acronym for five design principles:

### 1. **S**ingle Responsibility Principle (SRP)
A class should have one, and only one, reason to change. Each class should have a single responsibility.
- **File:** [srp.py](srp.py)

### 2. **O**pen/Closed Principle (OCP)
Software entities (classes, modules, functions) should be open for extension but closed for modification. You should be able to extend functionality without changing existing code.
- **File:** [ocp.py](ocp.py)

### 3. **L**iskov Substitution Principle (LSP)
Derived classes must be substitutable for their base classes. Objects of a superclass should be replaceable with objects of its subclasses without breaking the application.
- **File:** [lsp.py](lsp.py)

### 4. **I**nterface Segregation Principle (ISP)
Clients should not be forced to depend on interfaces they do not use. Many client-specific interfaces are better than one general-purpose interface.
- **File:** [isp.py](isp.py)

### 5. **D**ependency Inversion Principle (DIP)
High-level modules should not depend on low-level modules. Both should depend on abstractions. Abstractions should not depend on details; details should depend on abstractions.
- **File:** [dip.py](dip.py)

## Files

Each file in this repository contains Python code demonstrating the respective SOLID principle with examples and best practices.

## Benefits

- **Maintainability:** Code is easier to understand and modify
- **Flexibility:** Systems are easier to extend and adapt to change
- **Testability:** Code following SOLID principles is easier to unit test
- **Scalability:** Applications can grow without becoming unmaintainable
- **Reusability:** Well-designed components can be reused across projects

## Getting Started

Review each Python file to understand the implementation and examples of each SOLID principle. Each file demonstrates both poor practices and improved implementations following the principle.
