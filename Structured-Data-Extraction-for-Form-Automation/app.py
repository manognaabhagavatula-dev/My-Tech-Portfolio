
# ==========================================
# STRUCTURED DATA EXTRACTION FOR FORM AUTOMATION
# ==========================================

# Required libraries
import os
import re

import streamlit as st
import spacy
import pandas as pd
import mysql.connector
from mysql.connector import Error


# ==========================================
# 1. STREAMLIT CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Structured Data Extraction",
    page_icon="📋",
    layout="centered"
)


# ==========================================
# 2. LOAD SPACY MODEL
# ==========================================

@st.cache_resource
def load_nlp_model():
    return spacy.load("en_core_web_sm")


nlp = load_nlp_model()


# ==========================================
# 3. DATABASE CONNECTION
# ==========================================

def get_db_connection():

    password = os.getenv("MYSQL_PASSWORD")

    if not password:
        raise ValueError(
            "MYSQL_PASSWORD environment variable is not set."
        )

    return mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=password,
        database="extracted_data"
    )


# ==========================================
# 4. EXTRACT ENTITIES
# ==========================================

def extract_entities(text):

    entities = {
        "Name": [],
        "Phone Number": [],
        "Address": [],
        "Email": []
    }

    # NLP entity extraction using spaCy
    doc = nlp(text)

    for ent in doc.ents:

        if ent.label_ == "PERSON":
            entities["Name"].append(ent.text)

        elif ent.label_ in ["GPE", "FAC"]:
            entities["Address"].append(ent.text)

    # Regex fallback for person name extraction
    # Supports common name introduction patterns

    name_pattern = (
        r"\b(?i:my name is|this is|i am|i'm|hello,?\s+i'm)"
        r"\s+(?!(?i:from|based|living|located|currently|"
        r"residing|working|studying|in)\b)"
        r"([A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,2})\b"
    )

    names = re.findall(
        name_pattern,
        text
    )

    entities["Name"].extend(names)

    # Phone number extraction using Regex
    phone_pattern = (
        r"\b(\d{3}[-.\s]?\d{3}[-.\s]?\d{4}|\d{10})\b"
    )

    phone_numbers = re.findall(
        phone_pattern,
        text
    )

    entities["Phone Number"].extend(phone_numbers)

    # Email extraction using Regex
    email_pattern = (
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    )

    emails = re.findall(
        email_pattern,
        text
    )

    entities["Email"].extend(emails)

    # Remove duplicate entities while preserving order
    for key in entities:

        entities[key] = list(
            dict.fromkeys(entities[key])
        )

    return entities


# ==========================================
# 5. CHECK DUPLICATE EMAIL
# ==========================================

def email_exists(email):

    connection = None
    cursor = None

    try:

        connection = get_db_connection()
        cursor = connection.cursor()

        sql = """
        SELECT COUNT(*)
        FROM extracted_entities
        WHERE email = %s
        """

        cursor.execute(sql, (email,))

        result = cursor.fetchone()[0]

        return result > 0

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# ==========================================
# 6. SAVE DATA TO DATABASE
# ==========================================

def save_to_database(data):

    connection = None
    cursor = None

    emails = data.get("Email", [])
    email = ", ".join(emails)

    if not email:

        st.warning(
            "No email address found. Data not saved."
        )

        return False

    try:

        # Check for duplicate email
        if email_exists(email):

            st.warning(
                f"Email '{email}' already exists. "
                "Data not saved."
            )

            return False

        connection = get_db_connection()
        cursor = connection.cursor()

        sql = """
        INSERT INTO extracted_entities
        (name, phone_number, address, email)
        VALUES (%s, %s, %s, %s)
        """

        values = (
            ", ".join(data.get("Name", [])),
            ", ".join(data.get("Phone Number", [])),
            ", ".join(data.get("Address", [])),
            email
        )

        cursor.execute(sql, values)

        connection.commit()

        return True

    except (Error, ValueError) as e:

        if connection and connection.is_connected():
            connection.rollback()

        st.error(
            f"Error saving to database: {e}"
        )

        return False

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# ==========================================
# 7. LOAD DATA FROM DATABASE
# ==========================================

def load_from_database():

    connection = None
    cursor = None

    try:

        connection = get_db_connection()

        cursor = connection.cursor(
            dictionary=True
        )

        sql = """
        SELECT *
        FROM extracted_entities
        ORDER BY id ASC
        """

        cursor.execute(sql)

        records = cursor.fetchall()

        df = pd.DataFrame(records)

        return df

    except (Error, ValueError) as e:

        st.error(
            f"Error loading database: {e}"
        )

        return None

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# ==========================================
# 8. STREAMLIT USER INTERFACE
# ==========================================

st.title("Structured Data Extraction")

st.subheader(
    "Automated Entity Recognition Using NLP"
)

st.write(
    "Enter unstructured text to extract "
    "names, phone numbers, addresses and email addresses."
)

user_input = st.text_area(
    "Enter unstructured text:",
    height=150,
    placeholder="Enter your text here..."
)


# ==========================================
# 9. EXTRACT AND SAVE DATA
# ==========================================

if st.button("Extract Data", type="primary"):

    if user_input.strip():

        extracted_data = extract_entities(user_input)

        st.subheader("Extracted Entities")

        st.json(extracted_data)

        if save_to_database(extracted_data):

            st.success(
                "Data saved successfully!"
            )

    else:

        st.warning(
            "Please enter unstructured text."
        )


# ==========================================
# 10. DISPLAY DATABASE RECORDS
# ==========================================

st.divider()

st.subheader("Database Records")

if st.button("Show Database"):

    df = load_from_database()

    if df is not None:

        if not df.empty:

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.success(
                f"Total records: {len(df)}"
            )

        else:

            st.info(
                "No records available in the database."
            )
