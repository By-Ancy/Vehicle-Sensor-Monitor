# Vehicle-Sensor-Monitor
A python based vehicle sensor monitoring and validation system that simulates a basic automotive ECU functionality

**Project:** Vehicle Sensor Monitoring and Validation System  
**Programming Language:** Python  
**Libraries:** Pandas, Pytest  
**Domain:** Automotive Embedded Software

---

## 1. Project Overview

The objective of this project is to simulate a basic automotive ECU sensor monitoring system.

The application reads simulated vehicle sensor data from a CSV file, processes the readings, validates them against predefined operating limits and identifies abnormal conditions.

**Sensors monitored:**
- Vehicle speed
- Engine temperature
- Battery voltage

**Overall workflow:**

CSV Data → Data Reading → Data Processing → Sensor Validation → Output

---

## 2. Software Architecture

Software architecture describes how different components of an application are organised and how they interact with each other.

In this project, the application is divided into separate modules, each having a specific responsibility.

| Module | Responsibility |
|---|---|
| `sensor_reader.py` | Reads CSV data using Pandas |
| `data_validator.py` | Validates sensor readings |
| `main.py` | Coordinates the application |
| `test_validator.py` | Tests the validation functionality |

**Important concept: Modularity**

Modularity means dividing a software application into smaller, independent components.

Benefits:
- Easier code maintenance.
- Easier debugging.
- Better code organisation.
- Individual modules can be tested independently.

**Separation of concerns:** Each module should focus on a specific responsibility instead of handling everything in one file.

---

## 3. Data Processing Using Pandas

**What is Pandas?**

Pandas is a Python library used for data manipulation and analysis.

In this project, Pandas is used to read and process vehicle sensor data.

### Important Pandas functions

| Function | Purpose |
|---|---|
| `pd.read_csv()` | Reads CSV data into a DataFrame |
| `isnull()` | Identifies missing values |
| `any()` | Checks whether any values satisfy a condition |
| `pd.to_numeric()` | Converts values into numeric format |
| `iterrows()` | Iterates through DataFrame rows |

### What is a DataFrame?

A DataFrame is a two-dimensional tabular data structure consisting of rows and columns.

Example:

| Timestamp | Vehicle Speed | Engine Temperature |
|---|---:|---:|
| 10:00:01 | 60 | 85 |
| 10:00:02 | 80 | 95 |
| 10:00:03 | 120 | 115 |

### Data validation vs. data processing

- **Data processing:** Reading, organising and transforming raw data.
- **Data validation:** Checking whether the data meets predefined requirements.

For example, converting a temperature value from text to a number is data processing. Checking whether that temperature exceeds the acceptable limit is application-level validation.

---

## 4. Sensor Validation Logic

Sensor validation checks whether a sensor reading falls within its predefined operating limits.

Example:

```python
SENSOR_LIMITS = {
    "vehicle_speed": (0, 180),
    "engine_temperature": (60, 110),
    "battery_voltage": (11, 14.5)
}
```

The validation function compares the received value against the minimum and maximum limits.

```python
if minimum <= value <= maximum:
    return "NORMAL"
else:
    return "WARNING"
```

**Important concept: Threshold-based validation**

Threshold-based validation compares a parameter against predefined minimum and maximum values.

Example:

- Temperature = 85°C → NORMAL
- Temperature = 115°C → WARNING

Note: These are illustrative limits used for this project, not actual manufacturer-specific ECU specifications.

---

## 5. Software Testing Fundamentals

**What is software testing?**

Software testing is the process of evaluating an application to identify defects and verify that it behaves according to its requirements.

The main objective is to ensure that the software produces the expected results under different conditions.

### What is Unit Testing?

Unit testing involves testing individual units or components of software independently.

A unit can be a function, method or small module.

In this project, `validate_sensor()` is the unit being tested.

Example:

```python
def test_normal_vehicle_speed():
    result = validate_sensor("vehicle_speed", 80)
    assert result == "NORMAL"
```

The test checks whether the validation function produces the expected result.

### What is Pytest?

Pytest is a Python testing framework used to write and execute automated tests.

It helps:
- Discover test functions automatically.
- Execute multiple test cases.
- Verify expected results.
- Identify failures.
- Generate test reports.

**Important conventions:**
- Test files generally start with `test_`.
- Test functions must start with `test_`.
- `assert` checks whether a condition is true.

Run tests using:

```bash
python -m pytest -v
```

---

## 6. Types of Testing Implemented

### 6.1 Positive Testing

Checks whether the application behaves correctly with valid inputs.

Example:

```python
validate_sensor("engine_temperature", 85)
```

Expected result: `NORMAL`

### 6.2 Negative Testing

Checks whether the application correctly handles abnormal or invalid inputs.

Example:

```python
validate_sensor("engine_temperature", 115)
```

Expected result: `WARNING`

### 6.3 Boundary Value Analysis (BVA)

Tests values at the boundaries of acceptable operating limits.

For engine temperature, the acceptable range is 60–110°C.

| Input | Expected result |
|---:|---|
| 59 | WARNING |
| 60 | NORMAL |
| 110 | NORMAL |
| 111 | WARNING |

Purpose: Verify that the application handles minimum and maximum limits correctly.

### 6.4 Exception Testing

Verifies whether the application raises the expected exception when it receives invalid input.

Example:

```python
with pytest.raises(ValueError):
    validate_sensor("unknown_sensor", 50)
```

This verifies that an unknown sensor raises a `ValueError`.

### 6.5 Parameterized Testing

Allows multiple sets of inputs to be tested using a single test function.

Pytest provides:

```python
@pytest.mark.parametrize()
```

Instead of writing separate test functions for every temperature, multiple input values and expected results can be supplied to one test.

### 6.6 Regression Testing

Regression testing verifies that existing functionality continues to work after code changes or software updates.

Example:

If the sensor validation logic is modified, previously implemented test cases are executed again to ensure that the changes have not broken existing functionality.

---

## 7. Important Pytest Concepts

| Concept | Meaning |
|---|---|
| Test case | A specific scenario used to verify software behaviour |
| Test function | A Python function containing test logic |
| Assertion | Checks whether actual and expected results match |
| Actual result | What the application produces |
| Expected result | What the application should produce |
| PASS | Actual result matches expected result |
| FAIL | Actual result differs from expected result |
| Exception | An error condition raised during execution |

### Common Python exceptions used in this project

- `ValueError`: Correct data type, but an invalid value or unsupported input.
- `TypeError`: An operation receives an inappropriate data type.
- `FileNotFoundError`: The requested file cannot be found.

---

## 8. Error Handling

Error handling allows an application to respond appropriately to unexpected situations instead of terminating unexpectedly.

Python uses `try` and `except` blocks.

Example:

```python
try:
    sensor_data = pd.read_csv(file_path)

except FileNotFoundError:
    print("File not found")
```

In this project, error handling is used when reading sensor data and validating inputs.

---

## 9. Git and GitHub Basics

**Git:** A version control system used to track changes in source code.

**GitHub:** An online platform used to host Git repositories and collaborate on software projects.

### Important Git commands

| Command | Purpose |
|---|---|
| `git clone` | Copies a remote repository |
| `git status` | Displays the current repository status |
| `git add .` | Stages changes |
| `git commit -m` | Saves a snapshot of changes |
| `git push` | Uploads local commits to GitHub |
| `git pull` | Retrieves remote changes |

### What is a commit?

A commit is a recorded snapshot of changes made to a repository.

Meaningful commit messages make it easier to understand the development history.

Example:

```bash
git commit -m "Implement sensor validation logic"
```

---

## 10. Key Concepts to Remember for Automotive Software Roles

| Concept | Relevance to automotive software |
|---|---|
| Modular programming | Organising ECU software into manageable components |
| Data validation | Checking sensor and input values |
| Unit testing | Verifying individual software functions |
| Boundary testing | Verifying behaviour around operating limits |
| Negative testing | Checking abnormal operating conditions |
| Regression testing | Ensuring software changes don't break existing functionality |
| Automated testing | Executing test cases efficiently |
| Error handling | Handling unexpected inputs and failures |
| Version control | Tracking software changes and releases |

**Important distinction:** Pytest is a general-purpose Python testing framework. Automotive software verification may also involve specialised tools, test environments and standards such as Automotive SPICE (ASPICE).

---



---

## Quick Revision – Key Takeaways

- **Python:** Programming language used to develop the application.
- **Pandas:** Library used for reading and processing structured data.
- **DataFrame:** Tabular data structure in Pandas.
- **Modularity:** Dividing software into smaller components.
- **Unit Testing:** Testing individual software units.
- **Pytest:** Framework used to automate Python testing.
- **Assertion:** Verifies whether actual results match expected results.
- **BVA:** Tests minimum and maximum boundaries.
- **Negative Testing:** Tests abnormal and invalid inputs.
- **Regression Testing:** Checks whether existing functionality still works after changes.
- **Git:** Tracks changes in source code.
- **GitHub:** Hosts and manages code repositories.

**Project takeaway:** This project demonstrates a basic software development and testing workflow, from reading sensor data to implementing validation logic and verifying its behaviour through automated unit tests.
