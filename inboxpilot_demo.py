"""
InboxPilot - Simplified Demo Version
A multi-agent email triage system (using sample data for demo)

Author: Vaithulla Mohamed Muhni
Track: Enterprise Agents
Date: November 15, 2025
"""

import os
import json
import time
from datetime import datetime
from typing import Dict, List, Any

# Sample email data (simulating Gmail)
SAMPLE_EMAILS = [
    {
        "id": "email_001",
        "from": "customer@example.com",
        "subject": "URGENT: Order #12345 not received",
        "body": "Hi, I ordered item #12345 three weeks ago and it still hasn't arrived. This is very frustrating. Please help!",
        "timestamp": "2025-11-15T09:30:00"
    },
    {
        "id": "email_002",
        "from": "sales@prospect.com",
        "subject": "Interested in your enterprise plan",
        "body": "Hello, I represent a company with 500 employees. We're interested in your enterprise pricing. Can you send us a quote?",
        "timestamp": "2025-11-15T10:15:00"
    },
    {
        "id": "email_003",
        "from": "accounts@company.com",
        "subject": "Invoice payment confirmation",
        "body": "This is to confirm that invoice #INV-2025-1234 has been paid. Amount: $5,000. Thank you for your business.",
        "timestamp": "2025-11-15T10:45:00"
    },
    {
        "id": "email_004",
        "from": "team@internal.com",
        "subject": "Team meeting tomorrow at 2 PM",
        "body": "Reminder: We have our weekly team meeting tomorrow at 2 PM in the conference room. Please prepare your updates.",
        "timestamp": "2025-11-15T11:00:00"
    },
    {
        "id": "email_005",
        "from": "spam@malicious.com",
        "subject": "You won $1,000,000!!!",
        "body": "Congratulations! You have won one million dollars. Click here immediately to claim your prize now!!!",
        "timestamp": "2025-11-15T11:30:00"
    },
    {
        "id": "email_006",
        "from": "support@customer.com",
        "subject": "How do I reset my password?",
        "body": "I forgot my password and the reset link isn't working. Can someone help me access my account?",
        "timestamp": "2025-11-15T12:00:00"
    },
    {
        "id": "email_007",
        "from": "billing@client.com",
        "subject": "Question about recent charge",
        "body": "I see a charge of $299 on my credit card from your company. Can you provide details about what this is for?",
        "timestamp": "2025-11-15T12:30:00"
    },
    {
        "id": "email_008",
        "from": "leadgen@prospect.com",
        "subject": "Demo request for next week",
        "body": "Hi, we'd like to schedule a product demo for next week. We're particularly interested in the reporting features. Are you available Tuesday afternoon?",
        "timestamp": "2025-11-15T13:00:00"
    }
]


class MockGeminiModel:
    """Mock Gemini model for demo purposes (no API key needed)"""
    
    def generate_content(self, prompt: str) -> 'MockResponse':
        """Simulate Gemini responses based on prompt content"""
        return MockResponse(prompt)


class MockResponse:
    """Mock response object"""
    
    def __init__(self, prompt: str):
        self.prompt = prompt
        self.text = self._generate_mock_response(prompt)
    
    def _generate_mock_response(self, prompt: str) -> str:
        """Generate realistic mock responses based on prompt type"""
        
        # Classification
        if "Classify this email" in prompt:
            if "URGENT" in prompt or "not received" in prompt:
                return '{"category": "Support", "urgency": "High"}'
            elif "Interested in" in prompt or "pricing" in prompt or "Demo request" in prompt:
                return '{"category": "Sales", "urgency": "Normal"}'
            elif "Invoice" in prompt or "payment" in prompt or "charge" in prompt:
                return '{"category": "Billing", "urgency": "Normal"}'
            elif "team meeting" in prompt or "internal" in prompt:
                return '{"category": "Internal", "urgency": "Low"}'
            elif "won" in prompt and "million" in prompt:
                return '{"category": "Spam", "urgency": "Low"}'
            else:
                return '{"category": "Support", "urgency": "Normal"}'
        
        # Summarization
        elif "summarizing customer emails" in prompt:
            if "Order" in prompt:
                return "SUMMARY: Customer reports order #12345 not received after 3 weeks, frustrated\nENTITIES: Order ID: 12345, Duration: 3 weeks"
            elif "enterprise plan" in prompt:
                return "SUMMARY: Prospect company (500 employees) requesting enterprise pricing quote\nENTITIES: Company size: 500 employees, Interest: enterprise plan"
            elif "Invoice payment" in prompt:
                return "SUMMARY: Payment confirmation for invoice INV-2025-1234, amount $5,000\nENTITIES: Invoice: INV-2025-1234, Amount: $5,000"
            elif "Team meeting" in prompt:
                return "SUMMARY: Reminder for weekly team meeting tomorrow at 2 PM\nENTITIES: Time: Tomorrow 2 PM, Type: Weekly team meeting"
            elif "won" in prompt:
                return "SUMMARY: Spam email claiming lottery prize win\nENTITIES: Amount: $1,000,000 (fraudulent)"
            elif "reset my password" in prompt:
                return "SUMMARY: User needs help resetting password, reset link not working\nENTITIES: Issue: Password reset, Problem: Link not working"
            elif "recent charge" in prompt:
                return "SUMMARY: Customer inquiry about $299 charge on credit card\nENTITIES: Amount: $299, Type: Charge inquiry"
            elif "Demo request" in prompt:
                return "SUMMARY: Prospect requesting product demo next week, interested in reporting features\nENTITIES: Time: Next week Tuesday, Interest: Reporting features"
            else:
                return "SUMMARY: Customer inquiry requiring response\nENTITIES: None specified"
        
        # Reply generation
        elif "drafting professional email replies" in prompt:
            if "Support" in prompt and "High" in prompt:
                return "Dear Customer,\n\nI sincerely apologize for the delay with your order #12345. This is not the experience we want for our customers. Let me investigate this immediately and get back to you within 2 hours with a tracking update and resolution.\n\nThank you for your patience.\n\nBest regards"
            elif "Sales" in prompt and "enterprise" in prompt:
                return "Hello,\n\nThank you for your interest in our enterprise plan! I'd be happy to prepare a customized quote for your 500-employee organization.\n\nCould you please share:\n- Your specific feature requirements\n- Expected usage volume\n- Preferred start date\n\nI'll have a detailed proposal ready for you within 24 hours.\n\nBest regards"
            elif "Billing" in prompt:
                return "Hello,\n\nThank you for reaching out. The $299 charge corresponds to your monthly subscription for our Professional plan, which renewed on November 1st, 2025.\n\nI can send you a detailed invoice breakdown if needed. Please let me know if you have any questions.\n\nBest regards"
            elif "Internal" in prompt:
                return "Thanks for the reminder! I'll be there with my updates prepared.\n\nSee you tomorrow at 2 PM."
            elif "Spam" in prompt:
                return "[NO REPLY - SPAM DETECTED]"
            elif "password" in prompt:
                return "Hello,\n\nI'm sorry you're having trouble with the password reset. Let me help you:\n\n1. Please try using this direct reset link: [link]\n2. If that doesn't work, I can manually send you a temporary password\n\nPlease let me know which option works best for you.\n\nBest regards"
            else:
                return "Thank you for your email. We've received your message and will respond within 24 hours.\n\nBest regards"
        
        return "Mock response generated"


class ClassifierAgent:
    """Agent that classifies emails by category and urgency"""
    
    def __init__(self, model):
        self.model = model
        print("✓ ClassifierAgent initialized")
    
    def classify(self, email: Dict[str, Any]) -> Dict[str, str]:
        """Classify email into category and urgency"""
        prompt = f"""
You are an email classification agent for a business inbox.

Email Subject: {email['subject']}
From: {email['from']}
Body:
{email['body']}

Classify this email with:
1. category: one of [Sales, Support, Billing, Internal, Spam, Other]
2. urgency: one of [High, Normal, Low]

Respond as JSON with keys: category, urgency.
"""
        response = self.model.generate_content(prompt)
        try:
            data = json.loads(response.text)
            return {
                "category": data.get("category", "Other"),
                "urgency": data.get("urgency", "Normal")
            }
        except:
            return {"category": "Other", "urgency": "Normal"}


class SummarizerAgent:
    """Agent that summarizes emails and extracts entities"""
    
    def __init__(self, model):
        self.model = model
        print("✓ SummarizerAgent initialized")
    
    def summarize(self, email: Dict[str, Any]) -> Dict[str, str]:
        """Generate summary and extract entities"""
        prompt = f"""
You are an assistant summarizing customer emails for a busy enterprise.

Email Subject: {email['subject']}
From: {email['from']}
Body:
{email['body']}

1. Write a one-sentence summary in plain English.
2. Extract any key entities (names, company, dates, amounts, order IDs) as a short comma-separated list.

Respond in the following format:

SUMMARY: ...
ENTITIES: ...
"""
        response = self.model.generate_content(prompt)
        text = response.text
        summary = ""
        entities = ""
        
        for line in text.splitlines():
            if line.startswith("SUMMARY:"):
                summary = line.replace("SUMMARY:", "").strip()
            elif line.startswith("ENTITIES:"):
                entities = line.replace("ENTITIES:", "").strip()
        
        return {
            "summary": summary or "Email received",
            "entities": entities or "None"
        }


class ReplyAgent:
    """Agent that drafts professional email replies"""
    
    def __init__(self, model):
        self.model = model
        print("✓ ReplyAgent initialized")
    
    def draft_reply(self, email: Dict[str, Any], classification: Dict[str, str]) -> str:
        """Draft a professional reply"""
        prompt = f"""
You are an AI assistant drafting professional email replies.

Category: {classification['category']}
Urgency: {classification['urgency']}
From: {email['from']}
Subject: {email['subject']}
Body:
{email['body']}

Write a concise, polite reply from the business side. 
Don't hallucinate details. If information is missing, ask 1–2 clarifying questions.

Reply in plain text only.
"""
        response = self.model.generate_content(prompt)
        return response.text.strip()


class LoggerAgent:
    """Agent that logs processed emails to CSV"""
    
    def __init__(self, output_file: str = "inbox_pilot_log.csv"):
        self.output_file = output_file
        self._initialize_csv()
        print(f"✓ LoggerAgent initialized (output: {output_file})")
    
    def _initialize_csv(self):
        """Create CSV with headers if it doesn't exist"""
        if not os.path.exists(self.output_file):
            with open(self.output_file, 'w', encoding='utf-8') as f:
                f.write("Timestamp,Email_ID,From,Subject,Category,Urgency,Summary,Entities,Suggested_Reply\n")
    
    def log_email(self, record: Dict[str, Any]) -> None:
        """Append email record to CSV"""
        with open(self.output_file, 'a', encoding='utf-8') as f:
            # Escape commas and quotes in fields
            subject = record.get("subject", "").replace('"', '""')
            summary = record.get("summary", "").replace('"', '""')
            entities = record.get("entities", "").replace('"', '""')
            reply = record.get("suggested_reply", "").replace('"', '""')
            
            fields = [
                record.get("timestamp", ""),
                record.get("id", ""),
                record.get("from", ""),
                f'"{subject}"',
                record.get("category", ""),
                record.get("urgency", ""),
                f'"{summary}"',
                f'"{entities}"',
                f'"{reply}"',
            ]
            f.write(",".join(fields) + "\n")


class TriageAgent:
    """Orchestrator agent that coordinates the email processing pipeline"""
    
    def __init__(self, classifier, summarizer, reply_agent, logger):
        self.classifier = classifier
        self.summarizer = summarizer
        self.reply_agent = reply_agent
        self.logger = logger
        print("✓ TriageAgent (Orchestrator) initialized")
    
    def process_email(self, email: Dict[str, Any]) -> Dict[str, Any]:
        """Process a single email through the entire pipeline"""
        print(f"\n📧 Processing: {email['subject'][:50]}...")
        
        # Step 1: Classify
        classification = self.classifier.classify(email)
        print(f"   Category: {classification['category']} | Urgency: {classification['urgency']}")
        
        # Step 2: Summarize
        summary_data = self.summarizer.summarize(email)
        print(f"   Summary: {summary_data['summary'][:60]}...")
        
        # Step 3: Generate reply
        reply = self.reply_agent.draft_reply(email, classification)
        print(f"   Reply drafted ({len(reply)} chars)")
        
        # Step 4: Log
        record = {
            "timestamp": datetime.now().isoformat(),
            "id": email["id"],
            "from": email["from"],
            "subject": email["subject"],
            "category": classification["category"],
            "urgency": classification["urgency"],
            "summary": summary_data["summary"],
            "entities": summary_data["entities"],
            "suggested_reply": reply
        }
        
        self.logger.log_email(record)
        print(f"   ✅ Logged to CSV")
        
        return record


class SessionStore:
    """Simple session management to track processed emails"""
    
    def __init__(self, state_file: str = "session_state.json"):
        self.state_file = state_file
        self.state = {
            "processed_ids": [],
            "last_run": None,
            "total_processed": 0
        }
        self._load()
        print(f"✓ SessionStore initialized ({len(self.state['processed_ids'])} emails in history)")
    
    def _load(self):
        """Load state from disk"""
        if os.path.exists(self.state_file):
            with open(self.state_file, 'r') as f:
                self.state = json.load(f)
    
    def save(self):
        """Save state to disk"""
        with open(self.state_file, 'w') as f:
            json.dump(self.state, f, indent=2)
    
    def mark_processed(self, email_id: str):
        """Mark an email as processed"""
        if email_id not in self.state["processed_ids"]:
            self.state["processed_ids"].append(email_id)
            self.state["total_processed"] += 1
        self.save()
    
    def is_processed(self, email_id: str) -> bool:
        """Check if email was already processed"""
        return email_id in self.state["processed_ids"]
    
    def update_last_run(self):
        """Update last run timestamp"""
        self.state["last_run"] = datetime.now().isoformat()
        self.save()


def main():
    """Main application entry point"""
    
    print("=" * 70)
    print("🤖 InboxPilot - AI Email Triage & Smart Reply Agent")
    print("=" * 70)
    print("Track: Enterprise Agents")
    print("Author: Vaithulla Mohamed Muhni")
    print("Mode: Demo (using sample emails)")
    print("=" * 70)
    print()
    
    # Initialize mock Gemini model (no API key needed for demo)
    print("🔧 Initializing components...")
    model = MockGeminiModel()
    
    # Initialize agents
    classifier = ClassifierAgent(model)
    summarizer = SummarizerAgent(model)
    reply_agent = ReplyAgent(model)
    logger = LoggerAgent(output_file="inbox_pilot_log.csv")
    
    # Initialize orchestrator
    triage_agent = TriageAgent(
        classifier=classifier,
        summarizer=summarizer,
        reply_agent=reply_agent,
        logger=logger
    )
    
    # Initialize session management
    session = SessionStore()
    
    print()
    print("=" * 70)
    print("🚀 Starting email processing...")
    print("=" * 70)
    
    # Process emails
    processed_count = 0
    skipped_count = 0
    
    for email in SAMPLE_EMAILS:
        # Check if already processed
        if session.is_processed(email["id"]):
            skipped_count += 1
            print(f"\n⏭️  Skipping {email['id']} (already processed)")
            continue
        
        # Process email
        triage_agent.process_email(email)
        session.mark_processed(email["id"])
        processed_count += 1
        
        # Small delay to make it visible
        time.sleep(0.5)
    
    # Update session
    session.update_last_run()
    
    # Print summary
    print()
    print("=" * 70)
    print("📊 Processing Complete!")
    print("=" * 70)
    print(f"✅ Processed: {processed_count} emails")
    print(f"⏭️  Skipped: {skipped_count} emails (already processed)")
    print(f"📁 Results saved to: inbox_pilot_log.csv")
    print(f"💾 Session state saved to: session_state.json")
    print()
    print("🎯 Key Concepts Demonstrated:")
    print("   ✓ Multi-agent system (5 specialized agents)")
    print("   ✓ Agent orchestration (TriageAgent)")
    print("   ✓ Session & state management (SessionStore)")
    print("   ✓ Observability (logging & metrics)")
    print("   ✓ Tools (CSV logger, mock email fetcher)")
    print()
    print("💡 Next steps:")
    print("   1. Open inbox_pilot_log.csv to see processed emails")
    print("   2. Run again to see session management (skips processed emails)")
    print("   3. Check session_state.json for persistent state")
    print("=" * 70)


if __name__ == "__main__":
    main()
