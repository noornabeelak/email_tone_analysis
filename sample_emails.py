"""
Sample email data for testing the tone analyzer.
"""

SAMPLE_EMAILS = [
    {
        "id": 1,
        "subject": "Project Update - Great Progress!",
        "content": """
        Hi Team,
        
        I'm excited to share some fantastic news about our current project! 
        We've made incredible progress this week and are ahead of schedule. 
        The client is absolutely thrilled with our work so far.
        
        Everyone has been doing an amazing job, and I want to personally 
        thank each of you for your dedication and hard work. This is 
        exactly the kind of excellence we strive for!
        
        Keep up the great work!
        
        Best regards,
        Sarah
        """
    },
    {
        "id": 2,
        "subject": "URGENT: Server Issue - Immediate Action Required",
        "content": """
        URGENT NOTICE
        
        Our production server is down and we need immediate action! 
        This is a critical issue affecting all our customers.
        
        Please drop everything and focus on resolving this ASAP. 
        I need hourly updates until this is resolved.
        
        This is absolutely critical - we cannot afford any delays!
        
        Contact me immediately with status updates.
        
        John
        """
    },
    {
        "id": 3,
        "subject": "Meeting Follow-up",
        "content": """
        Dear Colleagues,
        
        I hope this message finds you well. Following our meeting yesterday, 
        I would like to provide a summary of the key points discussed.
        
        Please find attached the meeting minutes for your review. 
        I would appreciate your feedback by Friday if possible.
        
        Should you have any questions or require clarification on any 
        of the discussed items, please do not hesitate to contact me.
        
        Thank you for your time and consideration.
        
        Respectfully,
        Michael
        """
    },
    {
        "id": 4,
        "subject": "Hey! Quick question",
        "content": """
        Hey everyone!
        
        Quick question - does anyone know what time the team lunch is tomorrow? 
        I totally forgot to check the calendar and want to make sure I don't miss it!
        
        Thanks! :)
        
        - Alex
        """
    },
    {
        "id": 5,
        "subject": "Disappointed with Recent Performance",
        "content": """
        Team,
        
        I need to address some serious concerns about our recent performance. 
        The quality of work has been disappointing, and we're falling behind 
        on multiple projects.
        
        This is unacceptable and needs to be addressed immediately. 
        I'm frustrated with the lack of attention to detail and the 
        missed deadlines.
        
        We need to have a serious discussion about improving our standards. 
        This cannot continue.
        
        Regards,
        Manager
        """
    },
    {
        "id": 6,
        "subject": "Weekly Status Report",
        "content": """
        Good morning,
        
        Please find below the weekly status report for your review:
        
        - Project A: On track, 75% complete
        - Project B: Slight delay, working on resolution
        - Project C: Completed ahead of schedule
        
        All deliverables are being met according to the established timeline. 
        No major issues to report at this time.
        
        Please let me know if you need any additional information.
        
        Thanks,
        Jennifer
        """
    },
    {
        "id": 7,
        "subject": "Thank You for Your Hard Work",
        "content": """
        Dear Team,
        
        I wanted to take a moment to express my sincere gratitude for the 
        outstanding work you've all been doing. Your dedication and 
        professionalism have not gone unnoticed.
        
        The recent project completion was truly exceptional, and I'm 
        incredibly proud to work with such a talented group of individuals. 
        Your efforts have made a significant impact on our success.
        
        Thank you for everything you do!
        
        With appreciation,
        Director
        """
    },
    {
        "id": 8,
        "subject": "Concerned About Budget Overruns",
        "content": """
        Hi,
        
        I'm writing to express my concern about the recent budget overruns 
        on the marketing campaign. We're already 20% over budget and 
        the campaign is only halfway through.
        
        This is worrying and we need to find a solution quickly. 
        Can we schedule a meeting to discuss cost-cutting measures?
        
        I'm not happy about this situation and need to see immediate 
        action to get costs under control.
        
        Let me know your availability.
        
        Finance Manager
        """
    }
]

# Email categories for testing different tones
EMAIL_CATEGORIES = {
    "positive": [1, 7],  # Enthusiastic and appreciative emails
    "negative": [5, 8],  # Disappointed and concerned emails
    "urgent": [2],       # Critical and time-sensitive emails
    "formal": [3, 6],    # Professional and structured emails
    "casual": [4],       # Informal and friendly emails
    "neutral": [6]       # Balanced and informational emails
}
