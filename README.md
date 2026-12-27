🛡️ FraudGuard AI

AI-Powered Financial Fraud Detection and Transaction Analytics System

FraudGuard AI is a machine learning-based project designed to identify potentially fraudulent financial transactions and provide transaction analytics through an interactive Streamlit dashboard.

🚀 Features



Fraud Detection: Predict potentially fraudulent transactions using a Random Forest model.

Single Transaction Prediction: Analyze individual transactions and calculate fraud risk scores.

Batch Prediction: Upload CSV files and analyze multiple transactions.

Transaction Analytics: Visualize transaction distribution and fraud cases by transaction type.

Model Performance: View model evaluation metrics and feature importance.

Downloadable Results: Export batch prediction results as CSV files.



🧰 Technology Stack







Category

Technologies









Programming

Python





Data Analysis

Pandas, NumPy





Machine Learning

Scikit-learn





Database

MySQL





Visualization

Streamlit, Plotly, Matplotlib





Model Storage

Joblib





Development

Jupyter Notebook, Git, GitHub







🏗️ System Architecture

PaySim Dataset (CSV)

&#x20;       |

&#x20;       v

Data Cleaning \& Preprocessing

&#x20;       |

&#x20;       v

Feature Engineering

&#x20;       |

&#x20;       v

Machine Learning Model

(Random Forest)

&#x20;       |

&#x20;       v

Fraud Prediction \& Risk Score

&#x20;       |

&#x20;       v

Streamlit Web Application

&#x20;       |

&#x20;       v

Analytics \& Visualization



📊 Dataset

This project uses the PaySim synthetic mobile money transaction dataset.

Dataset source: PaySim on Kaggle

The dataset contains transaction information, account balances and fraud labels.

Note: The machine learning model was developed using a 500,000-record sample. The dataset is synthetic and does not represent real banking transactions.

🤖 Machine Learning

The project uses Random Forest classification to identify potentially fraudulent transactions.

Model evaluation includes:



Accuracy

Precision

Recall

F1-score

Confusion Matrix

Feature Importance



💻 Installation and Setup



Clone the repository:



git clone YOUR\_GITHUB\_REPOSITORY\_URL





Navigate to the project directory:



cd FraudGuard-AI





Install dependencies:



pip install -r requirements.txt





Run the Streamlit application:



streamlit run app.py





Open the local URL displayed in your terminal.



📁 Project Structure

FraudGuard-AI/

│

├── app.py

├── requirements.txt

├── README.md

├── .gitignore

│

├── data/

│   ├── raw/

│   ├── processed/

│   └── sample/

│

├── models/

│   ├── fraud\_detection\_model.pkl

│   └── model\_features.pkl

│

├── notebooks/

│   └── 01\_data\_understanding.ipynb

│

├── reports/

│   ├── analytics\_summary.csv

│   ├── transaction\_type\_analysis.csv

│   ├── final\_model\_comparison.csv

│   └── feature\_importance.csv

│

├── sql/

├── src/

└── tests/



⚠️ Disclaimer

FraudGuard AI is an academic project developed for educational and demonstration purposes. Its predictions are based on synthetic data and should not be treated as validated real-world financial security decisions.

👨‍💻 Project Status

Developed as an advanced academic project using Python, Machine Learning, MySQL and Streamlit.




# AI-Powered-Financial-Fraud-Detection-System
 c63b79336d998d3ae9dff72f5f3e4110fa833bcf
