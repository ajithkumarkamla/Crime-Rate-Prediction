import random

def predict_crime_risk(latitude, longitude, crime_type, time_hour):
    """
    Simulated Machine Learning Model for Crime Prediction.
    
    In a real scenario, this would load a saved .pkl model (RandomForest/LogisticRegression)
    and predict based on historical data. 
    
    Here we use heuristic logic + randomization for demonstration.
    """
    
    # Heuristic 1: Late night hours (10 PM - 4 AM) have higher risk
    if time_hour >= 22 or time_hour <= 4:
        base_risk = 0.7
    else:
        base_risk = 0.3
        
    # Heuristic 2: Certain crime types might be more 'random' or 'clustered'
    if crime_type in ['Theft', 'Robbery']:
        base_risk += 0.2
        
    # Add random element to simulate complex factors
    random_factor = random.uniform(-0.1, 0.2)
    final_score = base_risk + random_factor
    
    # Cap between 0 and 1
    final_score = max(0.0, min(1.0, final_score))
    
    if final_score > 0.7:
        return "High Risk Zone", "red", final_score * 100
    elif final_score > 0.4:
        return "Moderate Risk Zone", "orange", final_score * 100
    else:
        return "Safe Zone", "green", final_score * 100

def generate_hotspots():
    """
    Returns a list of dummy lat/long coords that are 'Hotspots'
    Used for plotting on the map.
    """
    # Example coordinates (Center of a generic city, e.g., Mumbai/Delhi/New York)
    # Let's assume a generic center 19.0760, 72.8777 (Mumbai equivalent for example)
    base_lat = 19.0760
    base_lon = 72.8777
    
    hotspots = []
    for _ in range(10):
        lat = base_lat + random.uniform(-0.05, 0.05)
        lon = base_lon + random.uniform(-0.05, 0.05)
        hotspots.append({'lat': lat, 'lng': lon, 'intensity': random.randint(5, 10)})
        
    return hotspots
