# Algorithm Homework

This project contains two tasks implemented with standard Python data structures.

## How to Start

On Windows, it is better to use **cmd** or **PowerShell**.

### 1. Create a virtual environment

```cmd
python -m venv .venv
```

### 2. Activate the environment

```cmd
.venv\Scripts\activate
```

After activation, `(.venv)` should appear in the command prompt.

### 3. Install dependencies

```cmd
pip install -r requirements.txt
```

### 4. Run the required file

```cmd
python task_1.py
```

or

```cmd
python task_2.py
```

## Task Descriptions

### Task 1: Request Processing Simulation

The [task_1.py](task_1.py) file simulates a service center that processes requests using a queue (`queue.Queue`).

What the program does:

- creates new requests with random data;
- adds them to the queue;
- processes several requests per cycle;
- shows how many requests remain in the queue;
- temporarily pauses incoming requests if the queue becomes too large.

The program runs continuously until the user stops it with `Ctrl+C`.

### Task 2: Palindrome Checker

The [task_2.py](task_2.py) file checks whether a string is a palindrome using `collections.deque`.

What the program does:

- normalizes text by ignoring case and spaces;
- compares characters from the beginning and the end of the string;
- returns `True` if the string is a palindrome and `False` otherwise;
- works in interactive mode until the user types `exit` or presses `Ctrl+C`.

## Run Examples

```cmd
python task_1.py
```

```cmd
python task_2.py
```
