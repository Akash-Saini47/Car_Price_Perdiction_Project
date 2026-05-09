# Car Price Prediction Project

## Overview

Car Price Prediction Project is a machine learning application that estimates the resale price of a car based on key vehicle attributes such as age, kilometers driven, mileage, engine capacity, power, seating capacity, seller type, fuel type, and transmission type.

The project includes the complete workflow for car price prediction: dataset preparation, exploratory analysis and model development in a Jupyter Notebook, trained regression models saved as pickle files, feature scaling artifacts, and a Tkinter-based desktop application for interactive price prediction.

## Key Features

- Predicts car resale prices using a trained machine learning regression model.
- Provides a desktop GUI built with Tkinter.
- Accepts important vehicle details including age, kilometers driven, mileage, engine, power, seats, fuel type, seller type, and transmission.
- Uses saved preprocessing and scaling objects for consistent prediction.
- Includes multiple trained model files for comparison and reuse.
- Stores both raw and cleaned car datasets for analysis and model development.

## Project Structure

```text
Car_Price_Perdiction_Project/
├── app/
│   ├── carpricepredictionapp.py
│   └── car_bg.png
├── data/
│   ├── cars_dataset.csv
│   └── cleaned_cars_dataset.csv
├── saved_models/
│   ├── DecisionTreeRegressor.pkl
│   ├── Lasso.pkl
│   ├── LinearRegression.pkl
│   ├── RandomForestRegressor.pkl
│   ├── Ridge.pkl
│   └── SVR.pkl
├── saved_scaling/
│   └── scaler.pkl
├── main.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Tkinter
- Pillow
- Jupyter Notebook

## Machine Learning Workflow

The model development workflow is maintained in `main.ipynb`. The notebook covers the major steps required to build a car price prediction system:

1. Loading the car dataset.
2. Cleaning and preparing the data.
3. Performing exploratory data analysis.
4. Encoding categorical variables such as seller type, fuel type, and transmission.
5. Scaling numerical features.
6. Training multiple regression models.
7. Saving trained models and preprocessing artifacts.
8. Using the best-performing model in the desktop application.

The deployed application currently uses `RandomForestRegressor.pkl` for prediction and `scaler.pkl` for feature scaling.

## Input Features

The prediction application uses the following inputs:

- Vehicle age
- Kilometers driven
- Mileage
- Engine capacity
- Maximum power
- Number of seats
- Seller type
- Fuel type
- Transmission type

These inputs are transformed into the same feature format used during model training before being passed to the trained regression model.

## Installation

Clone the repository:

```bash
git clone https://github.com/Akash-Saini47/Car_Price_Perdiction_Project.git
cd Car_Price_Perdiction_Project
```

Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Run the desktop application from the project root:

```bash
python app/carpricepredictionapp.py
```

After launching the application, enter the required vehicle details and click the prediction button to generate the estimated car price.

## Model Artifacts

The `saved_models/` directory contains trained regression models, including:

- Linear Regression
- Ridge Regression
- Lasso Regression
- Decision Tree Regressor
- Random Forest Regressor
- Support Vector Regressor

The `saved_scaling/` directory contains the saved scaler used to preprocess input features before prediction.

## Dataset

The `data/` directory contains:

- `cars_dataset.csv`: Original dataset used for model development.
- `cleaned_cars_dataset.csv`: Cleaned dataset used for training and evaluation.

## Future Improvements

- Add model evaluation metrics directly to the README.
- Replace hardcoded local asset paths with project-relative paths.
- Add input validation for all numeric fields.
- Improve the GUI layout for smaller screens.
- Add a web-based interface using Flask or Streamlit.
- Add automated tests for preprocessing and prediction logic.

## Author

Akash Saini
