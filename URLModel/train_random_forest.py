# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
# import joblib

# # Load the dataset
# dataset = pd.read_csv('preprocessed_dataset.csv')

# # Prepare the data
# X = dataset.drop(columns=['status'])  # Assuming 'status' is the target column
# y = dataset['status']
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# # Train the Random Forest model
# random_forest_model = RandomForestClassifier(n_estimators=100, random_state=42)
# random_forest_model.fit(X_train, y_train)

# # Evaluate the model
# y_pred = random_forest_model.predict(X_test)
# accuracy = accuracy_score(y_test, y_pred)
# classification_rep = classification_report(y_test, y_pred)
# conf_matrix = confusion_matrix(y_test, y_pred)

# print(f'Accuracy: {accuracy}')
# print(f'Classification Report:\n{classification_rep}')
# print(f'Confusion Matrix:\n{conf_matrix}')

# # Save the model
# joblib.dump(random_forest_model, 'random_forest_model.pkl')

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load the preprocessed dataset
df = pd.read_csv('preprocessed_dataset.csv')

# Separate features and labels
X = df.drop('status', axis=1)
y = df['status']

# Save feature names
feature_names = X.columns.tolist()
joblib.dump(feature_names, 'feature_names.pkl')

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save the trained model
joblib.dump(model, 'random_forest_model.pkl')

# Evaluate the model (optional)
accuracy = model.score(X_test, y_test)
print(f"Model accuracy: {accuracy}")
