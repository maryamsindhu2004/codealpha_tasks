import nltk
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json
import random
import os

# Ensure NLTK data is downloaded
def download_nltk_resources():
    try:
        nltk.data.find('tokenizers/punkt')
        nltk.data.find('tokenizers/punkt_tab')
        nltk.data.find('corpora/wordnet')
        nltk.data.find('corpora/stopwords')
    except LookupError:
        nltk.download('punkt')
        nltk.download('punkt_tab')
        nltk.download('wordnet')
        nltk.download('stopwords')

download_nltk_resources()

lemmatizer = WordNetLemmatizer()

class FAQEngine:
    def __init__(self, data_path):
        with open(data_path, 'r') as f:
            self.data = json.load(f)
        
        self.all_patterns = []
        self.tags = []
        self.intent_map = {}
        
        # Build the pattern list and map them to intents
        for intent in self.data['intents']:
            for pattern in intent['patterns']:
                self.all_patterns.append(pattern)
                self.tags.append(intent['tag'])
            self.intent_map[intent['tag']] = intent['responses']
        
        # Initialize Vectorizer
        self.vectorizer = TfidfVectorizer(tokenizer=self.preprocess, stop_words='english')
        self.tfidf_matrix = self.vectorizer.fit_transform(self.all_patterns)

    def preprocess(self, text):
        # Tokenize and lemmatize
        tokens = nltk.word_tokenize(text.lower())
        return [lemmatizer.lemmatize(token) for token in tokens if token.isalnum()]

    def get_response(self, user_query):
        # Vectorize user query
        query_vec = self.vectorizer.transform([user_query])
        
        # Compute cosine similarity
        similarities = cosine_similarity(query_vec, self.tfidf_matrix)
        
        # Get the index of the most similar pattern
        best_match_idx = similarities.argmax()
        confidence = similarities[0][best_match_idx]
        
        # Threshold for matching
        if confidence < 0.2:
            return "I'm sorry, I don't quite understand. Could you please rephrase or ask about admissions, programs, or campus life?"
        
        matched_tag = self.tags[best_match_idx]
        responses = self.intent_map[matched_tag]
        
        return random.choice(responses)

if __name__ == "__main__":
    # Test local
    engine = FAQEngine('faqs.json')
    print(engine.get_response("hi"))
    print(engine.get_response("what programs do you have?"))
