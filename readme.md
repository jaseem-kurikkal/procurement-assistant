Procurement Assistant Chatbot 
This project develops a prototype of a conversational AI assistant designed for procurement professionals. The assistant provides insights into a large procurement dataset from the State of California, allowing users to query data using natural language.

Objective
The primary objective is to demonstrate the feasibility of building an AI-driven chatting assistant capable of:

Interacting with users via a conversational interface.

Retrieving and analyzing information from a procurement dataset stored in MongoDB.

Providing relevant answers to procurement-related inquiries.

 Dataset
The project utilizes a dataset containing information on large purchases made by the State of California. This dataset is expected to be in a CSV format (e.g., PcD.csv) within the project directory.

 Setup and Installation
Follow these steps to get the project up and running on your local machine.

1. Prerequisites
Before you begin, ensure you have the following installed:

Python 3.x

pip (Python package installer)

MongoDB Community Server: Make sure MongoDB is installed and the mongod command is available in your terminal's PATH.

MongoDB Shell (mongosh): For verifying data in MongoDB.

2. Clone the Repository (or ensure files are in one directory)
If you haven't already, ensure all project files (main.py, nlp_parser.py, db_queries.py, data_ingestion.py, and your PcD.csv dataset) are in the same directory.

3. Install Python Dependencies
Navigate to your project directory in the terminal and install the required Python libraries:

pip install pandas pymongo spacy
python -m spacy download en_core_web_sm

▶️ How to Run
Follow these steps in order to start the procurement assistant.

1. Start the MongoDB Server
Open a new terminal window and run the MongoDB server. Leave this terminal open.

mongod

2. Ingest the Data
Open a separate terminal window, navigate to your project directory, and run the data ingestion script. This will load your PcD.csv data into MongoDB. You only need to run this once, or if your data changes.

python data_ingestion.py

You should see a message indicating successful connection and data insertion (or that the collection already contains data).

3. Run the Conversational Assistant
In the same terminal window where you ran the data ingestion script (or another new one), run the main application script:

python main.py

💬 How to Use the Chatbot
Once the assistant is running, you will see a prompt: You:. Type your questions there.

Here are examples of queries the assistant can handle:

General Total Spending:

What is the total spending?

Total Spending for a Specific Period:

How much did we spend in March 2022?

What was the total spending in 2023?

Highest Spending Quarter:

Which quarter had the highest spending?

Which quarter of 2023 had the most spending?

Frequently Ordered Items:

What are the most frequently ordered items?

To exit the assistant, type quit and press Enter.

 Features
Conversational Interface: Interact with the assistant using natural language.

Intent Recognition: Uses NLP to understand user queries related to procurement data.

Entity Extraction: Identifies key information like dates, years, and quarters from queries.

MongoDB Integration: Stores and retrieves data efficiently using MongoDB.

Data Aggregation: Calculates total spending, identifies highest spending periods, and lists frequently ordered items.

 Technologies Used
Python 3.x

pandas: For data manipulation and CSV reading.

pymongo: Python driver for MongoDB.

spaCy: For Natural Language Processing (NLP) and intent recognition.

MongoDB: As the database management system.