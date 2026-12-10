 # MIS203 Basic Programming

## Week 01

## Student Information

- Name: Ümran Kılıç
- Student Number: 2404109051
- Department: Management Information Systems
- Career Goal: Data Analyst

## AI Tool Used

**AI Tool Used:** ChatGPT

**Prompt Used:** Create a simple Python program that asks the user for their name, department, age, and career goal, then prints a short student profile.

**What did you change?** I changed the program according to my own information and checked how the input and print functions work.

## Week 02

**AI Tool Used:** ChatGPT

**Prompt Used:** Write a Python program named grade_calculator.py that uses while True and break. Ask for a student name and score, check if the score is between 0 and 100, calculate the letter grade, print the result, and calculate the total number of students and average score.

**What did you change?** I changed the code to keep track of the total number of students and their scores. I also tested the program with different scores.

**What does break do in your program?** The break statement stops the loop when the user enters q.

## Week 03

- **AI Tool Used:** ChatGPT

- **Prompt Used:** Create a Python cinema ticket office program that asks for customer name, age, day, and student status. Validate age, day, and student input, apply the specified ticket pricing rules in order, print each ticket result with two decimal places, and print a summary of tickets sold, total revenue, average price, and free tickets.

- **What did you change?** I changed the code step by step and tested the program with different ages, days, and student answers. I also checked boundary ages to make sure the discount rules work correctly.

- **Tests:**
  1. Input: Age 65, weekday, not a student → Result: 100.00 TRY (Senior)
  2. Input: Age 12, weekend, student → Result: 150.00 TRY (Child)
  3. Input: Age 20, weekday, student → Result: 140.00 TRY (Student)

- **Why does the order of the rules matter?** The program applies only the first matching rule. For example, a 10-year-old student must get the Child discount, so the Child rule must come before the Student rule.

- # Week04

## Discover Your Hidden Personality ✨

### About the Project
Discover Your Hidden Personality is a simple Python quiz that helps users discover their personality type by answering four questions.

At the end of the quiz, the program shows a personality type based on the user's answers.

### Personality Types
- **The Sunshine:** Happy and energetic.
- **The Dreamer:** Creative and imaginative.
- **The Mystery:** Curious and interested in secrets.
- **The Thinker:** Calm and logical.

### Libraries Used
- `random`: Imported for random choices.
- `time`: Used to add a short waiting effect before showing the result.

### Python Concepts
- Variables
- If, elif, and else statements
- For loops
- User input and print statements

### How to Run
1. Open `personality_test.py`.
2. Run the Python file.
3. Answer the four questions by entering a number from 1 to 4.
4. Discover your hidden personality!

### Purpose
The purpose of this project is to practice basic Python concepts while creating a fun and interactive quiz.

**Thank you for playing!** 

# Lab 04 - Savings Planner

This program simulates monthly savings with interest and deposits.

**Test:** Starting balance 1000, monthly deposit 500, interest rate 1%, goal 3000.

**Result:** The goal was reached in 4 months with a final balance of 3070.80.

**Change after testing:** Added input validation to reject negative balances and interest rates, and non-positive deposits and goals.

## Week 08


**What did you change?** I selected my own cafe products and prices. I organized the program into three separate Python files.

**Tests:**
(To be completed after running the program.)

**Why three files?**

The `cafe.py` file contains the classes, `storage.py` handles reading and writing files, and `main.py` manages user input and the program menu. Using three files makes the code more organized and easier to understand and update.
