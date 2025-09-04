"""
Demo script to showcase the Email Tone Analyzer functionality.
"""

import json
import pandas as pd
from email_tone_analyzer import EmailToneAnalyzer, analyze_batch_emails
from sample_emails import SAMPLE_EMAILS, EMAIL_CATEGORIES


def print_separator(title=""):
    """Print a formatted separator."""
    print("\n" + "="*60)
    if title:
        print(f" {title} ".center(60, "="))
        print("="*60)
    print()


def demo_single_email_analysis():
    """Demonstrate single email analysis."""
    print_separator("SINGLE EMAIL ANALYSIS DEMO")
    
    analyzer = EmailToneAnalyzer()
    
    # Analyze a sample email
    sample_email = SAMPLE_EMAILS[0]['content']
    result = analyzer.analyze_email(sample_email)
    
    print("📧 Sample Email:")
    print("-" * 40)
    print(sample_email.strip())
    print("\n🔍 Analysis Results:")
    print("-" * 40)
    print(json.dumps(result, indent=2))


def demo_batch_analysis():
    """Demonstrate batch email analysis."""
    print_separator("BATCH EMAIL ANALYSIS DEMO")
    
    # Extract email contents
    email_contents = [email['content'] for email in SAMPLE_EMAILS]
    
    # Analyze all emails
    df = analyze_batch_emails(email_contents)
    
    print("📊 Batch Analysis Results:")
    print("-" * 50)
    
    # Display key metrics
    for idx, row in df.iterrows():
        email_id = idx + 1
        subject = SAMPLE_EMAILS[idx]['subject']
        tone = row['tone_category']
        polarity = row['sentiment']['polarity']
        intensity = row['emotional_intensity']
        
        print(f"Email {email_id}: {subject}")
        print(f"  Tone: {tone.upper()}")
        print(f"  Sentiment: {polarity:.3f}")
        print(f"  Intensity: {intensity:.3f}")
        print(f"  Summary: {row['analysis_summary']}")
        print()


def demo_tone_categorization():
    """Demonstrate tone categorization accuracy."""
    print_separator("TONE CATEGORIZATION ANALYSIS")
    
    analyzer = EmailToneAnalyzer()
    
    print("🎯 Tone Category Distribution:")
    print("-" * 40)
    
    tone_counts = {}
    
    for email in SAMPLE_EMAILS:
        result = analyzer.analyze_email(email['content'])
        tone = result['tone_category']
        tone_counts[tone] = tone_counts.get(tone, 0) + 1
        
        print(f"Email {email['id']}: {email['subject']}")
        print(f"  Detected Tone: {tone.upper()}")
        print()
    
    print("📈 Summary Statistics:")
    print("-" * 30)
    for tone, count in tone_counts.items():
        print(f"{tone.upper()}: {count} emails")


def demo_detailed_analysis():
    """Show detailed analysis for each email type."""
    print_separator("DETAILED ANALYSIS BY EMAIL TYPE")
    
    analyzer = EmailToneAnalyzer()
    
    for category, email_ids in EMAIL_CATEGORIES.items():
        print(f"\n📋 {category.upper()} EMAILS:")
        print("-" * 30)
        
        for email_id in email_ids:
            email = SAMPLE_EMAILS[email_id - 1]
            result = analyzer.analyze_email(email['content'])
            
            print(f"\nEmail {email_id}: {email['subject']}")
            print(f"Tone Category: {result['tone_category']}")
            print(f"Sentiment Polarity: {result['sentiment']['polarity']}")
            print(f"Emotional Intensity: {result['emotional_intensity']}")
            print(f"Formality Level: {result['formality_level']}")
            print(f"Tone Indicators: {result['tone_indicators']}")
            print(f"Summary: {result['analysis_summary']}")


def demo_performance_metrics():
    """Show performance and efficiency metrics."""
    print_separator("PERFORMANCE METRICS")
    
    import time
    
    analyzer = EmailToneAnalyzer()
    
    # Test single email performance
    start_time = time.time()
    result = analyzer.analyze_email(SAMPLE_EMAILS[0]['content'])
    single_time = time.time() - start_time
    
    # Test batch performance
    email_contents = [email['content'] for email in SAMPLE_EMAILS]
    start_time = time.time()
    df = analyze_batch_emails(email_contents)
    batch_time = time.time() - start_time
    
    print("⚡ Performance Statistics:")
    print("-" * 30)
    print(f"Single email analysis: {single_time:.4f} seconds")
    print(f"Batch analysis ({len(email_contents)} emails): {batch_time:.4f} seconds")
    print(f"Average per email: {batch_time/len(email_contents):.4f} seconds")
    print(f"Emails per second: {len(email_contents)/batch_time:.2f}")
    
    print(f"\n📊 Analysis Statistics:")
    print("-" * 25)
    print(f"Total emails analyzed: {len(email_contents)}")
    print(f"Average word count: {df['word_count'].mean():.1f} words")
    print(f"Tone distribution:")
    tone_dist = df['tone_category'].value_counts()
    for tone, count in tone_dist.items():
        print(f"  {tone}: {count} ({count/len(df)*100:.1f}%)")


def interactive_demo():
    """Interactive demo for user input."""
    print_separator("INTERACTIVE EMAIL ANALYSIS")
    
    analyzer = EmailToneAnalyzer()
    
    print("💬 Enter your own email text for analysis (type 'quit' to exit):")
    print("-" * 60)
    
    while True:
        print("\n📧 Email Text:")
        email_text = input("> ")
        
        if email_text.lower() in ['quit', 'exit', 'q']:
            break
        
        if not email_text.strip():
            print("Please enter some text to analyze.")
            continue
        
        try:
            result = analyzer.analyze_email(email_text)
            print("\n🔍 Analysis Result:")
            print("-" * 20)
            print(json.dumps(result, indent=2))
        except Exception as e:
            print(f"Error analyzing email: {e}")


def main():
    """Run the complete demo."""
    print("🚀 EMAIL TONE ANALYZER DEMO")
    print("=" * 60)
    print("This demo showcases the capabilities of the Email Tone Analyzer")
    print("for analyzing emotional tone, sentiment, and formality in emails.")
    
    # Run all demo functions
    demo_single_email_analysis()
    demo_batch_analysis()
    demo_tone_categorization()
    demo_detailed_analysis()
    demo_performance_metrics()
    
    # Ask if user wants interactive demo
    print_separator()
    response = input("Would you like to try the interactive demo? (y/n): ")
    if response.lower() in ['y', 'yes']:
        interactive_demo()
    
    print_separator("DEMO COMPLETE")
    print("Thank you for trying the Email Tone Analyzer!")
    print("The analyzer is ready for production use with your email data.")


if __name__ == "__main__":
    main()
