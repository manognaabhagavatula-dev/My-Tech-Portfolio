# Structured Data Extraction for Form Automation

## 📌 Project Overview

A Python-based Natural Language Processing (NLP) project developed to extract structured information from unstructured text using spaCy, Named Entity Recognition (NER), and Regular Expressions.

The project identifies person names and location-related entities using spaCy's pre-trained NLP model. A Regex-based fallback is also implemented to identify names introduced through common expressions such as "My name is" and "This is". Phone numbers and email addresses are extracted using Regular Expressions.

The application follows an information extraction workflow that includes text processing, entity recognition, data organization, duplicate email validation, and storage in a MySQL database.

A Streamlit web application provides an interactive interface for extracting information, displaying results, and retrieving previously stored records.

## 🎯 Objectives

- Understand and implement Natural Language Processing techniques.
- Extract meaningful information from unstructured text.
- Identify person names using Named Entity Recognition.
- Improve name extraction using Regex-based fallback patterns.
- Extract address-related entities using spaCy.
- Identify phone numbers and email addresses using Regular Expressions.
- Organize extracted information into structured fields.
- Remove duplicate entities from extraction results.
- Validate email addresses against existing database records.
- Store extracted information in a MySQL database.
- Develop an interactive application using Streamlit.

## 📊 Input Data

The application accepts unstructured text directly from users through the Streamlit interface.

The project also includes a `data.txt` file containing fictional sample input records for testing the extraction process.

Unlike traditional machine learning projects that require a predefined dataset, this application processes user-provided text dynamically.

### Sample Input

```text
My name is Grace Mitchell. I am from Lucknow, India.
My phone number is 202-555-0101.
My email address is grace.mitchell@example.com.
```

### Extracted Information

| Attribute | Extracted Value |
|---|---|
| Name | Grace Mitchell |
| Phone Number | 202-555-0101 |
| Address | Lucknow, India |
| Email | grace.mitchell@example.com |

### Important Entities

- `Name` – Identifies person names using spaCy's PERSON entity and Regex-based fallback patterns.
- `Phone Number` – Extracts phone numbers using Regex patterns.
- `Address` – Identifies location-related entities using GPE and FAC labels.
- `Email` – Extracts email addresses using Regex patterns.

## 🛠️ Technologies Used

- **Python 3.10** — Main programming language.
- **spaCy** — Natural Language Processing and Named Entity Recognition.
- **en_core_web_sm** — Pre-trained English language model for entity recognition.
- **Regular Expressions (Regex)** — Pattern-based extraction of names, phone numbers, and email addresses.
- **Pandas** — Data handling and database record display.
- **MySQL** — Relational database for storing extracted information.
- **MySQL Connector** — Establishes connectivity between Python and MySQL.
- **Streamlit** — Development of the interactive web application.
- **Anaconda** — Python environment management.
- **VS Code** — Development environment.

## 🔄 Project Workflow

### Step 1: Text Input and Processing

- Developed a Streamlit text area to accept unstructured text from users.
- Validated the input to ensure that empty text is not processed.
- Passed the input text to the entity extraction function.

### Step 2: Named Entity Recognition (NER)

- Implemented spaCy's `en_core_web_sm` model to identify meaningful entities from the input text.
- Used Named Entity Recognition to extract person names and location-related information.

The following entity labels are used:

- `PERSON` – Identifies person names.
- `GPE` – Identifies geopolitical entities such as cities and countries.
- `FAC` – Identifies facility-related entities.

### Step 3: Regex-Based Name Extraction

- Implemented Regex-based fallback logic to identify names when spaCy does not recognize them.
- Recognizes names introduced through common expressions such as "My name is", "This is", "I am", and "I'm".
- Uses capitalization patterns to identify likely person names.
- Combines the fallback results with spaCy extraction results.

### Step 4: Phone Number Extraction

- Implemented Regular Expressions to identify phone numbers.
- Used patterns to recognize 10-digit phone numbers and numbers containing common separators such as spaces, hyphens, and dots.
- Stored the extracted phone numbers under the Phone Number category.

### Step 5: Email Extraction

- Used Regex patterns to identify email addresses.
- Extracted email addresses from the input text.
- Stored the extracted values under the Email category.

### Step 6: Data Organization and Duplicate Removal

- Organized extracted information into four structured categories: Name, Phone Number, Address, and Email.
- Removed duplicate extracted values.
- Used order-preserving duplicate removal to retain the original sequence of extracted entities.

### Step 7: Duplicate Email Validation

- Checked whether the extracted email already exists in the MySQL database.
- Used a SQL `SELECT COUNT(*)` query to verify existing records.
- Displayed a warning when a duplicate email was detected.
- Prevented duplicate records from being inserted.

### Step 8: MySQL Database Integration

- Established a connection between Python and MySQL using MySQL Connector.
- Inserted validated extracted information into the `extracted_entities` table.
- Used parameterized SQL queries for database insertion.
- Committed successful database transactions.
- Implemented connection and cursor handling to close database resources.

### Step 9: Database Retrieval and Display

- Retrieved stored records using SQL `SELECT` queries.
- Used Pandas to organize the retrieved information into a DataFrame.
- Displayed database records through Streamlit.
- Arranged records in ascending order using the database ID.

## 🗄️ Database Structure

The project uses MySQL to store the extracted information.

| Attribute | Details |
|---|---|
| Database Name | extracted_data |
| Table Name | extracted_entities |
| Primary Key | id |
| Storage Type | Relational Database |
| Database Connectivity | MySQL Connector for Python |

### Table Columns

| Column | Data Type | Description |
|---|---|---|
| id | INT | Auto-increment primary key |
| name | VARCHAR(255) | Extracted person name |
| phone_number | VARCHAR(255) | Extracted phone number |
| address | VARCHAR(255) | Extracted address-related entities |
| email | VARCHAR(255) | Extracted email address with unique constraint |
| date | TIMESTAMP | Record creation timestamp |

### SQL Database Creation

The database and table were created using MySQL Workbench.

Execute the following SQL commands to create the database and table:

```sql
CREATE DATABASE IF NOT EXISTS extracted_data;

USE extracted_data;

CREATE TABLE IF NOT EXISTS extracted_entities (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    phone_number VARCHAR(255),
    address VARCHAR(255),
    email VARCHAR(255) UNIQUE,
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 🖥️ Application Interface

The application was developed using Streamlit to provide a simple and interactive interface.

### Main Features

- **Text Input:** Accepts unstructured text from users.
- **Extract Data:** Processes the input and displays extracted entities.
- **Entity Display:** Presents extracted information in structured JSON format.
- **Duplicate Validation:** Checks existing email records before insertion.
- **Database Storage:** Saves successfully validated information.
- **Show Database:** Retrieves and displays previously stored records.
- **Record Count:** Displays the total number of records retrieved from the database.

## 📈 Testing and Results

The application was tested using separate fictional sample records containing different names, phone numbers, addresses, and email addresses.

### Testing Observations

- Successfully extracted person names and location-related entities using spaCy and Regex fallback patterns.
- Extracted phone numbers and email addresses using Regex.
- Organized the extracted information into structured categories.
- Successfully inserted separate sample records into MySQL.
- Verified that existing email addresses are checked before insertion.
- Confirmed that duplicate email entries are prevented from being inserted.
- Retrieved stored records and displayed them in ascending ID order.

### Testing Summary

| Test Case | Result |
|---|---|
| Person name extraction | Successful |
| Regex-based name fallback | Successful |
| Phone number extraction | Successful |
| Email extraction | Successful |
| Location extraction | Successful |
| Data organization | Successful |
| MySQL record insertion | Successful |
| Duplicate email validation | Successful |
| Database retrieval | Successful |

**Current Testing Status:** Three separate sample records were successfully inserted and retrieved during application testing. Duplicate email validation was also tested successfully.

**Note:** The application currently processes one person's information per submission. Multiple people's information entered together may be stored as combined extracted values in a single database record.

## 🔍 Key Implementation Highlights

- **Named Entity Recognition:** Used spaCy to identify person names and location-related entities.
- **Regex-Based Name Fallback:** Improved name extraction for common name-introduction patterns.
- **Regex-Based Extraction:** Implemented pattern matching for phone numbers and email addresses.
- **Data Structuring:** Converted unstructured text into organized entity categories.
- **Duplicate Handling:** Removed repeated extracted values while preserving their order.
- **Database Validation:** Checked existing email records before inserting new information.
- **Parameterized Queries:** Used parameterized SQL statements for database operations.
- **Resource Management:** Handled database connections and cursors using proper cleanup.
- **Interactive Application:** Integrated NLP processing and database operations through Streamlit.

## 📁 Project Structure

```text
Structured-Data-Extraction-for-Form-Automation/
│
├── README.md
├── app.py
├── data.txt
└── requirements.txt
```

### Project Files

| File | Description |
|---|---|
| `README.md` | Project overview, implementation workflow, database details, and instructions. |
| `app.py` | Main Streamlit application containing NLP extraction, Regex processing, database validation, and retrieval operations. |
| `data.txt` | Fictional sample input text for testing the information extraction process. |
| `requirements.txt` | List of required Python libraries. |

## ⚙️ Installation and Usage

### Prerequisites

- Anaconda or Miniconda
- Python 3.10
- Git
- MySQL Server 8.0
- MySQL Workbench
- VS Code

### 1. Clone the Repository

```bash
git clone https://github.com/manognaabhagavatula-dev/My-Tech-Portfolio.git
```

### 2. Navigate to the Project Folder

```bash
cd "My-Tech-Portfolio/Structured-Data-Extraction-for-Form-Automation"
```

### 3. Create a Conda Environment

```bash
conda create -n formenv python=3.10 -y
```

### 4. Activate the Environment

```bash
conda activate formenv
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Download the spaCy Language Model

```bash
python -m spacy download en_core_web_sm
```

### 7. Configure MySQL

- Start MySQL Server.
- Open MySQL Workbench.
- Create the `extracted_data` database and `extracted_entities` table using the SQL commands provided in the Database Structure section.
- Ensure MySQL is running on the configured host and port.

### 8. Configure the Database Password

The application retrieves the MySQL password from the `MYSQL_PASSWORD` environment variable.

In Windows PowerShell, configure it securely:

```powershell
$securePassword = Read-Host "Enter MySQL password" -AsSecureString
$env:MYSQL_PASSWORD = [System.Net.NetworkCredential]::new("", $securePassword).Password
```

Do not hardcode passwords or upload database credentials to GitHub.

### 9. Run the Application

```bash
streamlit run app.py
```

The Streamlit application will open in your default web browser.

## 🚀 Future Improvements

- Implement advanced address extraction using NLP.
- Support multiple phone number formats and international numbers.
- Improve email validation and handle multiple email addresses individually.
- Enable bulk text processing.
- Extract information from PDF and Word documents.
- Add CSV and Excel export functionality.
- Implement database search, update, and delete operations.
- Improve entity recognition using custom-trained NLP models.
- Deploy the application for online access.

## 🎓 Skills Demonstrated

- Python Programming
- Natural Language Processing
- Named Entity Recognition
- spaCy
- Regular Expressions
- Text Processing and Information Extraction
- Data Structuring
- Streamlit Application Development
- MySQL Database Management
- SQL Queries
- Python–MySQL Connectivity
- Input Validation
- Duplicate Record Handling
- Database Integration

## 📝 Conclusion

The Structured Data Extraction for Form Automation project demonstrates how Natural Language Processing and Regular Expressions can be combined to convert unstructured text into structured information.

By integrating spaCy, Regex, Python, Streamlit, and MySQL, the application provides an approach to automated entity extraction, validation, storage, and retrieval.

The project provided practical experience in NLP implementation, text processing, database connectivity, and interactive application development.

---

**Thank you for exploring my project!**
