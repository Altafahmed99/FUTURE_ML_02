import pandas as pd
import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

def export_model():
    print("Loading dataset...")
    # Finds the processed dataset
    data_path = 'dataset/processed_tickets.csv'
    if not os.path.exists(data_path):
        data_path = 'data/processed_tickets.csv'
    
    if not os.path.exists(data_path):
        print("Error: Could not find processed_tickets.csv")
        return

    df = pd.read_csv(data_path)
    df['Cleaned_Text'] = df['Cleaned_Text'].fillna('')
    target_col = 'Topic_group' if 'Topic_group' in df.columns else 'Category'
    
    print(f"Training model on column: {target_col}...")
    vectorizer = TfidfVectorizer(max_features=2000)
    X = vectorizer.fit_transform(df['Cleaned_Text'])
    y = df[target_col]
    
    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)
    
    # Create models directory and save
    os.makedirs('models', exist_ok=True)
    print("Exporting models...")
    joblib.dump(vectorizer, 'models/vectorizer.pkl')
    joblib.dump(model, 'models/model.pkl')
    print("✅ Model exported successfully to models/ folder!")

if __name__ == "__main__":
    export_model()
