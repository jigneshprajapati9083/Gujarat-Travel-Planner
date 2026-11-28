import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import KMeans
import pickle

class TravelRecommender:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=1000)
        self.places_model = None
        self.hotels_model = None
        self.food_model = None
        
    def train_places_model(self, places_data):
        """Train ML model for place recommendations"""
        # Create features from description and category
        features = places_data['description'] + ' ' + places_data['category']
        tfidf_matrix = self.vectorizer.fit_transform(features)
        
        # Cluster places
        self.places_model = KMeans(n_clusters=5, random_state=42)
        self.places_model.fit(tfidf_matrix)
        
        return self.places_model
    
    def train_hotels_model(self, hotels_data):
        """Train ML model for hotel recommendations"""
        features = hotels_data['amenities'] + ' ' + hotels_data['price_range']
        tfidf_matrix = self.vectorizer.fit_transform(features)
        
        self.hotels_model = KMeans(n_clusters=5, random_state=42)
        self.hotels_model.fit(tfidf_matrix)
        
        return self.hotels_model
    
    def train_food_model(self, food_data):
        """Train ML model for food recommendations"""
        features = food_data['cuisine_type'] + ' ' + food_data['price_range']
        tfidf_matrix = self.vectorizer.fit_transform(features)
        
        self.food_model = KMeans(n_clusters=5, random_state=42)
        self.food_model.fit(tfidf_matrix)
        
        return self.food_model
    
    def recommend_places(self, user_preferences, top_n=10):
        """Recommend places based on user preferences"""
        if not self.places_model:
            return []
        
        # Transform user preferences
        user_vector = self.vectorizer.transform([user_preferences])
        
        # Get cluster for user preferences
        user_cluster = self.places_model.predict(user_vector)[0]
        
        # Return places from same cluster (simulated)
        return []
    
    def calculate_similarity(self, text1, text2):
        """Calculate similarity between two texts"""
        vectors = self.vectorizer.transform([text1, text2])
        similarity = cosine_similarity(vectors[0:1], vectors[1:2])
        return similarity[0][0]
    
    def save_model(self, filename):
        """Save trained model"""
        with open(filename, 'wb') as f:
            pickle.dump(self, f)
    
    @staticmethod
    def load_model(filename):
        """Load trained model"""
        with open(filename, 'rb') as f:
            return pickle.load(f)

# Example usage
if __name__ == '__main__':
    # Sample data
    places_data = pd.DataFrame({
        'description': ['Historic monument', 'Beautiful lake', 'Ancient temple'],
        'category': ['Historical', 'Nature', 'Religious']
    })
    
    recommender = TravelRecommender()
    recommender.train_places_model(places_data)
    
    # Save model
    recommender.save_model('travel_model.pkl')
    print('Model trained and saved successfully!')
