import nbformat as nbf
import os

def create_eda_notebook(filepath):
    nb = nbf.v4.new_notebook()
    
    cells = [
        nbf.v4.new_markdown_cell("# Travel Capstone: Exploratory Data Analysis (EDA)\nIn this notebook, we explore the Travel dataset consisting of Flights, Hotels, and Users."),
        nbf.v4.new_code_cell("import pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns\nimport warnings\nwarnings.filterwarnings('ignore')"),
        nbf.v4.new_markdown_cell("## 1. Load Datasets"),
        nbf.v4.new_code_cell("flights = pd.read_csv('travel_capstone dataset/flights.csv')\nhotels = pd.read_csv('travel_capstone dataset/hotels.csv')\nusers = pd.read_csv('travel_capstone dataset/users.csv')\n\nprint('Flights shape:', flights.shape)\nprint('Hotels shape:', hotels.shape)\nprint('Users shape:', users.shape)"),
        nbf.v4.new_markdown_cell("## 2. Basic Information & Missing Values"),
        nbf.v4.new_code_cell("display(flights.head())\ndisplay(flights.info())\ndisplay(flights.isnull().sum())"),
        nbf.v4.new_markdown_cell("## 3. Data Visualization\n### Flight Prices Distribution"),
        nbf.v4.new_code_cell("plt.figure(figsize=(10,6))\nsns.histplot(flights['price'], bins=50, kde=True)\nplt.title('Distribution of Flight Prices')\nplt.xlabel('Price')\nplt.show()"),
        nbf.v4.new_markdown_cell("### Flight Type vs Price"),
        nbf.v4.new_code_cell("plt.figure(figsize=(10,6))\nsns.boxplot(x='flightType', y='price', data=flights)\nplt.title('Flight Price by Flight Type')\nplt.show()"),
        nbf.v4.new_markdown_cell("### Top Hotel Destinations"),
        nbf.v4.new_code_cell("plt.figure(figsize=(12,6))\ntop_places = hotels['place'].value_counts().head(10)\nsns.barplot(x=top_places.values, y=top_places.index, palette='viridis')\nplt.title('Top 10 Hotel Destinations')\nplt.xlabel('Number of Bookings')\nplt.show()"),
        nbf.v4.new_markdown_cell("## 4. Merging Datasets\nWe merge Flights and Users based on `userCode`."),
        nbf.v4.new_code_cell("merged_df = pd.merge(flights, users, left_on='userCode', right_on='code', how='left')\ndisplay(merged_df.head())"),
        nbf.v4.new_markdown_cell("### Price Paid by Age"),
        nbf.v4.new_code_cell("plt.figure(figsize=(10,6))\nsns.scatterplot(x='age', y='price', hue='flightType', data=merged_df, alpha=0.5)\nplt.title('Flight Price vs User Age')\nplt.show()")
    ]
    
    nb['cells'] = cells
    with open(filepath, 'w') as f:
        nbf.write(nb, f)

def create_ml_notebook(filepath):
    nb = nbf.v4.new_notebook()
    
    cells = [
        nbf.v4.new_markdown_cell("# Travel Capstone: Machine Learning (Flight Price Prediction)\nWe will train a model to predict flight prices based on features like distance, time, and flight type."),
        nbf.v4.new_code_cell("import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestRegressor\nfrom sklearn.metrics import mean_squared_error, r2_score\nimport matplotlib.pyplot as plt\nimport seaborn as sns"),
        nbf.v4.new_markdown_cell("## 1. Load Data"),
        nbf.v4.new_code_cell("flights = pd.read_csv('travel_capstone dataset/flights.csv')\nflights.dropna(inplace=True)\nprint(flights.head())"),
        nbf.v4.new_markdown_cell("## 2. Feature Engineering"),
        nbf.v4.new_code_cell("# Convert categorical 'flightType' and 'agency' to dummy variables\ndf_model = pd.get_dummies(flights[['flightType', 'time', 'distance', 'agency', 'price']], drop_first=True)\nX = df_model.drop('price', axis=1)\ny = df_model['price']"),
        nbf.v4.new_markdown_cell("## 3. Train/Test Split"),
        nbf.v4.new_code_cell("X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nprint('Training size:', len(X_train))"),
        nbf.v4.new_markdown_cell("## 4. Train RandomForest Regressor"),
        nbf.v4.new_code_cell("rf = RandomForestRegressor(n_estimators=100, random_state=42)\nrf.fit(X_train, y_train)"),
        nbf.v4.new_markdown_cell("## 5. Evaluation"),
        nbf.v4.new_code_cell("y_pred = rf.predict(X_test)\nprint('RMSE:', np.sqrt(mean_squared_error(y_test, y_pred)))\nprint('R2 Score:', r2_score(y_test, y_pred))"),
        nbf.v4.new_markdown_cell("### Feature Importance"),
        nbf.v4.new_code_cell("importances = rf.feature_importances_\nfeatures = X.columns\nindices = np.argsort(importances)\n\nplt.figure(figsize=(10,6))\nplt.title('Feature Importances')\nplt.barh(range(len(indices)), importances[indices], color='b', align='center')\nplt.yticks(range(len(indices)), [features[i] for i in indices])\nplt.xlabel('Relative Importance')\nplt.show()")
    ]
    
    nb['cells'] = cells
    with open(filepath, 'w') as f:
        nbf.write(nb, f)

if __name__ == '__main__':
    eda_path = os.path.join(r"C:\Users\nikhi\OneDrive\Desktop\MAJOR PROJECTLABMENTIX\travel_capstone", "Travel_Capstone_EDA.ipynb")
    ml_path = os.path.join(r"C:\Users\nikhi\OneDrive\Desktop\MAJOR PROJECTLABMENTIX\travel_capstone", "Travel_Capstone_ML.ipynb")
    
    create_eda_notebook(eda_path)
    create_ml_notebook(ml_path)
    print("Notebooks created successfully!")
