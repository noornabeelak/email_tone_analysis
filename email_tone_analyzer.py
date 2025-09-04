"""
Efficient Email Tone Analyzer
Analyzes the emotional tone and sentiment of email content.
"""

import re
import json
from typing import Dict, List, Tuple
from textblob import TextBlob
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import pandas as pd

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')


class EmailToneAnalyzer:
    """
    Efficient email tone analyzer using multiple NLP techniques.
    """
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        
        # Tone indicators based on word patterns
        self.tone_indicators = {
            'positive': ['great', 'excellent', 'wonderful', 'amazing', 'fantastic', 'good', 'best', 'love', 'happy', 'pleased'],
            'negative': ['bad', 'terrible', 'awful', 'horrible', 'disappointed', 'angry', 'frustrated', 'upset', 'worried'],
            'urgent': ['urgent', 'asap', 'immediately', 'critical', 'emergency', 'rush', 'deadline', 'important'],
            'formal': ['respectfully', 'sincerely', 'regards', 'please', 'thank you', 'appreciate', 'consider'],
            'casual': ['hey', 'hi', 'thanks', 'cheers', 'cool', 'awesome', 'yeah', 'sure', 'no problem']
        }
    
    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess email text."""
        # Remove email headers and signatures
        text = re.sub(r'From:.*?\n', '', text, flags=re.IGNORECASE)
        text = re.sub(r'To:.*?\n', '', text, flags=re.IGNORECASE)
        text = re.sub(r'Subject:.*?\n', '', text, flags=re.IGNORECASE)
        text = re.sub(r'Sent:.*?\n', '', text, flags=re.IGNORECASE)
        
        # Remove URLs and email addresses
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def analyze_sentiment(self, text: str) -> Dict[str, float]:
        """Analyze sentiment using TextBlob."""
        blob = TextBlob(text)
        return {
            'polarity': blob.sentiment.polarity,  # -1 to 1
            'subjectivity': blob.sentiment.subjectivity  # 0 to 1
        }
    
    def analyze_tone_indicators(self, text: str) -> Dict[str, int]:
        """Count tone indicator words."""
        text_lower = text.lower()
        tone_scores = {}
        
        for tone, words in self.tone_indicators.items():
            count = sum(1 for word in words if word in text_lower)
            tone_scores[tone] = count
        
        return tone_scores
    
    def analyze_emotional_intensity(self, text: str) -> float:
        """Calculate emotional intensity based on punctuation and caps."""
        # Count exclamation marks and question marks
        exclamations = text.count('!')
        questions = text.count('?')
        
        # Count capitalized words (potential shouting)
        caps_words = len(re.findall(r'\b[A-Z]{2,}\b', text))
        
        # Calculate intensity score
        intensity = (exclamations * 0.3) + (questions * 0.2) + (caps_words * 0.1)
        return min(intensity, 1.0)  # Cap at 1.0
    
    def analyze_formality(self, text: str) -> float:
        """Analyze formality level of the email."""
        formal_indicators = ['please', 'thank you', 'sincerely', 'regards', 'respectfully']
        casual_indicators = ['hey', 'hi', 'thanks', 'cheers', 'cool', 'awesome']
        
        text_lower = text.lower()
        formal_count = sum(1 for word in formal_indicators if word in text_lower)
        casual_count = sum(1 for word in casual_indicators if word in text_lower)
        
        if formal_count + casual_count == 0:
            return 0.5  # Neutral
        
        return formal_count / (formal_count + casual_count)
    
    def get_tone_category(self, sentiment: Dict[str, float], tone_scores: Dict[str, int], 
                         intensity: float, formality: float) -> str:
        """Determine the overall tone category."""
        polarity = sentiment['polarity']
        
        # Determine primary tone
        if tone_scores['urgent'] > 0:
            return 'urgent'
        elif polarity > 0.1:
            return 'positive'
        elif polarity < -0.1:
            return 'negative'
        elif formality > 0.7:
            return 'formal'
        elif formality < 0.3:
            return 'casual'
        else:
            return 'neutral'
    
    def analyze_email(self, email_text: str) -> Dict:
        """Comprehensive email tone analysis."""
        # Preprocess text
        cleaned_text = self.preprocess_text(email_text)
        
        if not cleaned_text.strip():
            return {'error': 'No meaningful text found in email'}
        
        # Perform analyses
        sentiment = self.analyze_sentiment(cleaned_text)
        tone_scores = self.analyze_tone_indicators(cleaned_text)
        intensity = self.analyze_emotional_intensity(cleaned_text)
        formality = self.analyze_formality(cleaned_text)
        
        # Determine overall tone
        tone_category = self.get_tone_category(sentiment, tone_scores, intensity, formality)
        
        return {
            'tone_category': tone_category,
            'sentiment': {
                'polarity': round(sentiment['polarity'], 3),
                'subjectivity': round(sentiment['subjectivity'], 3)
            },
            'tone_indicators': tone_scores,
            'emotional_intensity': round(intensity, 3),
            'formality_level': round(formality, 3),
            'word_count': len(cleaned_text.split()),
            'analysis_summary': self._generate_summary(tone_category, sentiment, intensity, formality)
        }
    
    def _generate_summary(self, tone_category: str, sentiment: Dict, 
                         intensity: float, formality: float) -> str:
        """Generate a human-readable analysis summary."""
        polarity = sentiment['polarity']
        
        summary_parts = []
        
        # Sentiment
        if polarity > 0.1:
            summary_parts.append("The email has a positive sentiment")
        elif polarity < -0.1:
            summary_parts.append("The email has a negative sentiment")
        else:
            summary_parts.append("The email has a neutral sentiment")
        
        # Intensity
        if intensity > 0.5:
            summary_parts.append("with high emotional intensity")
        elif intensity > 0.2:
            summary_parts.append("with moderate emotional intensity")
        else:
            summary_parts.append("with low emotional intensity")
        
        # Formality
        if formality > 0.7:
            summary_parts.append("and a formal tone")
        elif formality < 0.3:
            summary_parts.append("and a casual tone")
        else:
            summary_parts.append("and a balanced tone")
        
        return ", ".join(summary_parts) + "."


def analyze_batch_emails(emails: List[str]) -> pd.DataFrame:
    """Analyze multiple emails and return results as DataFrame."""
    analyzer = EmailToneAnalyzer()
    results = []
    
    for i, email in enumerate(emails):
        result = analyzer.analyze_email(email)
        result['email_id'] = i + 1
        results.append(result)
    
    return pd.DataFrame(results)


if __name__ == "__main__":
    # Sample usage
    analyzer = EmailToneAnalyzer()
    
    sample_email = """
    Subject: Urgent: Project Deadline Extension Request
    
    Hi Team,
    
    I hope this email finds you well. I wanted to reach out regarding the current project deadline. 
    Unfortunately, we're facing some unexpected challenges that are making it difficult to meet 
    the original timeline. I would really appreciate if we could discuss extending the deadline 
    by one week.
    
    I understand this might cause some inconvenience, and I sincerely apologize for any disruption 
    this may cause to your schedules. We're working hard to resolve these issues as quickly as possible.
    
    Please let me know your thoughts at your earliest convenience.
    
    Thank you for your understanding.
    
    Best regards,
    John
    """
    
    result = analyzer.analyze_email(sample_email)
    print("Email Tone Analysis Result:")
    print(json.dumps(result, indent=2))
