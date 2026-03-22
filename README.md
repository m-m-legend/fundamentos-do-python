# 🐍 Python Fundamentals

A repository dedicated to storing **practical exercises** completed in the **Python course** from **UERJ**, covering the fundamentals of the language.

## 📋 Description

This repository contains exercises developed during the Python Fundamentals course offered by UERJ. The focus is to consolidate fundamental knowledge of the Python language, from basic concepts to more advanced structures, through intensive practice and real-world examples.

## 🎯 Objective

- 📚 Master the fundamentals of the Python language
- 💻 Practice through progressive exercises
- 🏗️ Understand data structures and control flow
- 🔧 Apply concepts to practical problems
- 📈 Preparation for advanced Python courses
- 🎓 Consolidate learning through practice

## 🎓 About the Course

- **Institution**: UERJ (State University of Rio de Janeiro)
- **Course**: Python Fundamentals
- **Level**: Beginner to Intermediate
- **Language**: Python 3.x

## 📂 Repository Structure

```
│   
├───geral
│       analise_vendas.py
│       cadastro_func.py
│       decimal_1.py
│       dic_info.py
│       dic_oper.py
│       funcao_dic.py
│       interface_loja.py
│       letra_palavra.py
│       limite_jedis.py
│       listaRep.py
│       lista_tupla.py
│       matriz.py
│       oper_mat.py
│       palindromo.py
│       tipos_copia.py
│       uti_Dic.py
│       valor_acima_media.py
│       vetOper.py
│       vetor_inverso.py
│       
├───Lista1_Prog1
│       format.py
│       numeros_pares.py
│       numeros_primos.py
│       numero_binario.py
│       palavra_tras_frente.py
│       porcentagem.py
│       prefeitura.py
│       produtos.py
│       produto_unitario.py
│       prog_A.py
│       soma.py
│       soma_par.py
│       temp.py
│       vetor_crescente.py
│       votos.py
│
├───Lista2_Prog1
│       base_dec.py
│       bina_p_dec.py
│       convert_bina.py
│       dec_p_bina.py
│       determinante.py
│       fahrenheit.py
│       mat_10.py
│
└───ord_busca
        bubble_decres.py
        bubble_sort.py
        busca_bin.py
        selection_decres.py
        selection_sort.py

```

## 🚀 Content

### 📖 Course Modules

#### **Lesson 1: Basic Fundamentals**
- Variables and assignment
- Data types (int, float, str, bool)
- Type conversion
- Basic input/output

#### **Lesson 2: Operators**
- Arithmetic operators (+, -, *, /, //, %, **)
- Comparison operators (==, !=, <, >, <=, >=)
- Logical operators (and, or, not)
- Compound assignment operator (+=, -=, etc)

#### **Lesson 3: Control Structures**
- Conditionals (if, elif, else)
- Loops (for, while)
- Break and Continue
- Nested structures

#### **Lesson 4: Functions**
- Function definition (def)
- Parameters and arguments
- Return values
- Variable scope
- Anonymous functions (lambda)
- *args and **kwargs

#### **Lesson 5: Data Structures**
- **Lists**: Creation, indexing, methods
- **Dictionaries**: Key-value pairs, access
- **Tuples**: Immutability, unpacking
- **Sets**: Set operations
- Comprehensions (list, dict, set)

#### **Lesson 6: Strings**
- Creation and manipulation
- String methods (upper, lower, split, join, etc)
- Formatting (f-strings, format(), %)
- Slicing and indexing
- Regular expressions (introduction)

#### **Lesson 7: Modules and Packages**
- Module import
- Creating your own modules
- Useful modules (os, sys, datetime, math, random)
- Pip and package installation

#### **Lesson 8: Error Handling**
- Try, except, else, finally
- Exception types
- Raising exceptions
- Custom exceptions

## 🛠️ Technologies

- ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
- Python 3.6+
- Standard library (stdlib)

### Libraries Used

```python
import os              # Operating system
import sys             # Interpreter
import json            # JSON
import csv             # CSV
import math            # Mathematics
import random          # Random numbers
import datetime        # Date and time
import re              # Regular expressions
```

## 📖 How to Use

1. **Clone the repository**:
   ```bash
   git clone https://github.com/m-m-legend/fundamentos-do-python.git
   cd fundamentos-do-python
   ```

2. **Install dependencies** 

3. **Run a script**

## 💡 Examples

### Example 1: Variables and Types

```python
# Data types
integer = 42
floating = 3.14
text = "Python"
boolean = True

# Type conversion
number_str = "123"
number_int = int(number_str)  # 123

# Input
name = input("What is your name? ")
print(f"Hello, {name}!")
```

### Example 2: Control Structures

```python
# Conditional
age = 18
if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# Loop
for i in range(5):
    print(f"Number: {i}")

# While
counter = 0
while counter < 10:
    print(counter)
    counter += 1
```

### Example 3: Lists and Dictionaries

```python
# List
numbers = [1, 2, 3, 4, 5]
numbers.append(6)
print(numbers[0])  # 1

# Dictionary
person = {
    "name": "John",
    "age": 25,
    "city": "Rio de Janeiro"
}
print(person["name"])  # John

# Comprehension
squares = [x**2 for x in range(10)]
```

### Example 4: Functions

```python
# Simple function
def greet(name):
    return f"Hello, {name}!"

# Function with multiple parameters
def calculate_average(grades):
    return sum(grades) / len(grades)

# Function with *args
def add(*numbers):
    return sum(numbers)

# Lambda
double = lambda x: x * 2
print(double(5))  # 10
```

### Example 5: Object-Oriented Programming

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        return f"My name is {self.name} and I am {self.age} years old"

# Usage
p = Person("Maria", 30)
print(p.introduce())
```

## 📚 Additional Resources

- **Python Documentation**: https://docs.python.org/3/
- **Real Python**: https://realpython.com/
- **W3Schools Python**: https://www.w3schools.com/python/
- **Automate the Boring Stuff**: https://automatetheboringstuff.com/
- **Python Crash Course**: https://nostarch.com/pythoncrashcourse2e

## 🤝 Contribution

This is a personal learning repository from the course. Suggestions, corrections and improvements are welcome through issues or pull requests.

## 📄 License

This project is under the [MIT](LICENSE) license - feel free to use it as a reference or basis for your own projects.

## 📞 Contact

- GitHub: [@m-m-legend](https://github.com/m-m-legend)
- Email: [nintendo_64m@outlook.com]

---

**Last update**: 2026  
**Status**: Active development  
**Course**: Python Fundamentals - UERJ
