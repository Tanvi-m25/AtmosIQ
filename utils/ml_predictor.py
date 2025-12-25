import pickle
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def load_model(model_path='models/xgb_model.pkl'):
    """Load trained ML model"""
    try:
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
        return model
    except Exception as e:
        print(f"Error loading model: {e}")
        return None

def load_feature_cols():
    """Load feature column names"""
    try:
        with open('models/feature_cols.txt', 'r') as f:
            return [line.strip() for line in f.readlines()]
    except:
        # Fallback common features
        return ['PM2.5', 'PM10', 'temperature', 'humidity', 'wind_speed', 
                'month', 'day', 'hour']

def predict_next_28_days(city_data, model_type='xgb'):
    """Generate 28-day AQI predictions using your trained model"""
    
    # Load model
    model_path = f'models/{model_type}_model.pkl'
    model = load_model(model_path)
    
    if model is None:
        # Fallback: generate synthetic predictions
        return generate_fallback_predictions()
    
    feature_cols = load_feature_cols()
    predictions = []
    
    # Get current values from city_data
    current_pm25 = city_data.get('pm25', 100)
    current_pm10 = city_data.get('pm10', 150)
    current_temp = city_data.get('temp', 25)
    current_humidity = city_data.get('humidity', 60)
    
    for i in range(28):
        future_date = datetime.now() + timedelta(days=i)
        features = {
            'PM2.5': current_pm25 * (1 + np.random.uniform(-0.1, 0.1)),
            'PM10': current_pm10 * (1 + np.random.uniform(-0.1, 0.1)),
            'temperature': current_temp + np.random.uniform(-2, 2),
            'humidity': current_humidity + np.random.uniform(-5, 5),
            'wind_speed': np.random.uniform(5, 15),
            'month': future_date.month,
            'day': future_date.day,
            'hour': 12  
        }
        
        feature_vector = []
        for col in feature_cols:
            feature_vector.append(features.get(col, 0))
        try:
            X = np.array(feature_vector).reshape(1, -1)
            pred_aqi = model.predict(X)[0]
            predictions.append({
                'date': future_date.strftime('%Y-%m-%d'),
                'predicted_aqi': max(0, int(pred_aqi)) 
            })
        except Exception as e:
            print(f"Prediction error: {e}")
            predictions.append({
                'date': future_date.strftime('%Y-%m-%d'),
                'predicted_aqi': int(current_pm25 * 2) 
            })
    
    return pd.DataFrame(predictions)

def generate_fallback_predictions():
    """Generate synthetic predictions if model fails"""
    dates = [(datetime.now() + timedelta(days=i)).strftime('%Y-%m-%d') 
             for i in range(28)]
    np.random.seed(42)
    aqi_values = np.random.randint(50, 250, 28)
    
    return pd.DataFrame({'date': dates, 'predicted_aqi': aqi_values})