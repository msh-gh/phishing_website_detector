Phishing Detection Tool
----------------------------------
 
## Table of Contents

- [Overview](#overview)
- [How It Works](#how-it-works)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Setup and Installation](#setup-and-installation)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgments](#acknowledgments)

## Overview

This project is a web-based Phishing Detection Tool designed to identify phishing websites with high accuracy. It utilizes a **Random Forest Classifier**, a robust machine learning model, to analyze various lexical and domain-based features of a URL.

The application is built with Python and Flask, providing a clean, intuitive user interface for users to quickly check the legitimacy of a URL before clicking on it. The primary goal is to enhance online security by providing a simple yet powerful tool to combat phishing attacks.

## How It Works

The detection process follows a simple four-step pipeline:

1.  **Input URL**: The user provides a URL through a simple web interface.
2.  **Feature Extraction**: The backend script (`feature_extraction.py`) processes the URL to extract a comprehensive set of features. These include:
    *   **Address Bar Features**: URL length, presence of IP addresses, use of shortening services, special characters (`@`, `//`), etc.
    *   **Domain-based Features**: Domain age, registration length, and DNS record status, retrieved using WHOIS lookups.
3.  **ML-Powered Prediction**: The feature vector is passed to a pre-trained **Random Forest Classifier** (`model.pkl`). The model, trained on the UCI Phishing Websites Data Set, classifies the URL as either "Legitimate" or "Phishing".
4.  **Display Result**: The prediction result is displayed to the user on the web page.

## Key Features

-   ✅ **Real-time Detection**: Instantly analyze URLs and get predictions.
-   ✅ **High Accuracy**: Leverages a powerful Random Forest model for reliable classification.
-   ✅ **User-Friendly Interface**: Simple and clean web UI for easy interaction.
-   ✅ **Comprehensive Feature Analysis**: Extracts over 30 features from URLs for in-depth analysis.
-   ✅ **Lightweight & Fast**: Built with Flask, ensuring a responsive user experience.

## Technology Stack

-   **Backend**: Python
-   **Web Framework**: Flask
-   **Machine Learning**: Scikit-learn
-   **Data Manipulation**: Pandas
-   **Domain Info**: `python-whois`

## Project Structure

```
phishing_detection_tool/
├── static/
│   └── style.css         # CSS for styling the web page
├── templates/
│   └── index.html        # HTML template for the user interface
├── model.pkl             # Pre-trained machine learning model
├── feature_extraction.py # Script for URL feature extraction logic
├── main.py               # Main Flask application file
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

## Setup and Installation

To set up the project on your local machine, please follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd phishing_detection_tool
    ```

2.  **Create and activate a virtual environment (recommended):**
    *For Windows:*
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```
    *For macOS/Linux:*
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

This project can be run in three ways: as a command-line tool or as a GUI window or as a web application.

### 1. Command-Line Interface (CLI)

For a quick check from your terminal:
```bash
python main.py
```
The application will then prompt you to enter a URL.

### 2. GUI Application (GUI)

To use the graphical user interface, run the Flask app:
```bash
python gui/app.py
```
### 3. Web Application (Web)
To use the web application, run following command in your terminal: 
streamlit run streamlit_app.py


## Contributing

Contributions are welcome! If you have suggestions for improvements, please feel free to fork the repository and submit a pull request.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request


AUTHOR
--------
M. SRIHARSHA
TS-RISE-CEH-2606
PROJECT 1 : Phishing Website Detection Tool

