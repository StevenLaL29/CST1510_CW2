# CST1510_CW2
 
# Project overview

This is the project overview where this application will allow the people to view, analyse and manage github, the repository data using a streamlit dashboard system. This also include security features such as authentication and it also has a AI Chatbot that will answer the questions about the database.

# Data source
this data will be collected from the Guthub rest API:
Such as the:
https://api.github.com/orgs/python/repos

The dataset includes:

- Repository name
- Programming language
- Stars
- Forks
- Open issues
- Repository size
- Creation date
- Last updated date

## Application Features

- User registration and login
- Password hashing using bcrypt
- SQLite database storage
- Data searching and sorting
- Interactive dashboard and charts
- Adding, editing and deleting records
- AI chatbot with conversation history

## How to Run the Application

Install the required Python libraries:

```bash
python -m pip install -r requirements.txt
```

Download the dataset:

```bash
python fetch_data.py
```

Load the data into the database:

```bash
python load_data.py
```

Launch the Streamlit application:

```bash
streamlit run main.py
```

## AI Setup

Firstly i started by creating a free API key using this website https://console.groq.com. the I copied the key to streamlit/secrets.toml.example to the streamlit/secrets.toml. The i need to replace the placeholde rwith your own API key and then needed to restart streamlit then type the username and password again to access it and then open ASK AI.

The real API key must not be uploaded to GitHub.


## Technologies Used

- Python
- Pandas
- Requests
- SQLite
- bcrypt
- Streamlit
- Groq API
- Git and GitHub

## Security

Passwords are hashed using bcrypt. Private API keys and
database files are excluded from GitHub using .gitignore.

## Created By

Steven Lal

Middlesex University

CST1510 - Coursework 2