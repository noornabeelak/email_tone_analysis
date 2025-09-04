# Email Tone Analyzer

An efficient NLP tool for analyzing the emotional tone, sentiment, and formality of email content.

## Features

- **Sentiment Analysis**: Analyzes positive, negative, and neutral sentiment using TextBlob
- **Tone Detection**: Identifies emotional tones (positive, negative, urgent, formal, casual, neutral)
- **Emotional Intensity**: Measures the emotional intensity based on punctuation and capitalization
- **Formality Analysis**: Determines the formality level of email communication
- **Batch Processing**: Efficiently analyzes multiple emails at once
- **Comprehensive Reporting**: Provides detailed analysis with human-readable summaries

## Installation

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

2. The analyzer will automatically download required NLTK data on first run.

## Quick Start

### Single Email Analysis

```python
from email_tone_analyzer import EmailToneAnalyzer

analyzer = EmailToneAnalyzer()

email_text = """
Hi Team,

I'm excited to share some fantastic news about our current project! 
We've made incredible progress this week and are ahead of schedule.

Best regards,
Sarah
"""

result = analyzer.analyze_email(email_text)
print(result)
```

### Batch Email Analysis

```python
from email_tone_analyzer import analyze_batch_emails

emails = [email1, email2, email3]  # List of email texts
df = analyze_batch_emails(emails)
print(df)
```

## Running the Demo

To see the analyzer in action with sample data:

```bash
python demo.py
```

This will run a comprehensive demo showing:
- Single email analysis
- Batch processing
- Tone categorization
- Performance metrics
- Interactive analysis

## Analysis Output

The analyzer provides the following metrics:

- **tone_category**: Overall tone (positive, negative, urgent, formal, casual, neutral)
- **sentiment**: Polarity (-1 to 1) and subjectivity (0 to 1)
- **tone_indicators**: Count of tone-specific words
- **emotional_intensity**: Intensity score based on punctuation and caps
- **formality_level**: Formality score (0 to 1)
- **word_count**: Number of words in the email
- **analysis_summary**: Human-readable summary

## Sample Data

The project includes 8 sample emails covering different tones:
- Positive/enthusiastic emails
- Negative/disappointed emails
- Urgent/critical emails
- Formal/professional emails
- Casual/friendly emails
- Neutral/informational emails

## Performance

The analyzer is optimized for efficiency:
- Fast text preprocessing
- Efficient sentiment analysis using TextBlob
- Minimal memory footprint
- Batch processing capabilities
- Typical processing speed: 50+ emails per second

## Use Cases

- **Customer Service**: Analyze customer email sentiment
- **HR**: Monitor workplace communication tone
- **Marketing**: Evaluate campaign response emails
- **Compliance**: Identify potentially problematic communications
- **Training**: Help employees improve email communication

## Customization

You can customize the analyzer by:
- Adding new tone indicator words
- Adjusting sentiment thresholds
- Modifying formality detection rules
- Extending emotional intensity calculations

## Dependencies

- textblob: Sentiment analysis
- nltk: Natural language processing
- pandas: Data manipulation
- numpy: Numerical operations
- scikit-learn: Machine learning utilities

## License

This project is open source and available under the MIT License.
