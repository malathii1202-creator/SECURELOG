SECURELOG 🔐

Security Log Analyzer & Threat Detection Dashboard

SECURELOG is a cybersecurity project developed using Python, Pandas and Streamlit. It helps monitor login events, analyze security logs and identify suspicious login activities.

Features

- Total login event statistics.
- Successful and failed login monitoring.
- IP address filtering.
- Username filtering.
- Login activity visualization.
- Repeated failed-login detection.
- Threat severity classification.

Technologies Used

- Python
- Pandas
- Streamlit
- CSV

Project Structure

SECURELOG/
│
├── app.py
├── sample_logs.csv
├── requirements.txt
└── README.md

How to Run Locally

1. Clone this repository.
2. Install the required dependencies:

pip install -r requirements.txt

3. Run the application:

streamlit run app.py

Live Application

https://securelog-dashboard.streamlit.app/

Project Purpose

The main objective of SECURELOG is to demonstrate basic security log analysis and identify potentially suspicious login patterns through a simple interactive dashboard.
