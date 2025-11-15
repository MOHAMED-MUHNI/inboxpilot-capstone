# InboxPilot - YouTube Video Script (≤3 minutes)

**Total Duration:** 2 minutes 50 seconds  
**Format:** Screen recording + voiceover OR talking head + slides

---

## 🎬 Scene 1: Hook & Introduction (0:00 - 0:20)

### Visual
- Title slide: "InboxPilot: AI Email Triage Agent"
- Quick montage of cluttered inbox → organized sheet

### Script
> "Hi, I'm Vaithulla Mohamed Muhni, and this is my capstone project for the Google x Kaggle Agents Intensive.
>
> My project is called **InboxPilot** – an AI-powered enterprise email agent that helps teams manage shared inboxes more efficiently.
>
> Let me show you how it works."

**Duration:** 20 seconds

---

## 🎬 Scene 2: The Problem (0:20 - 0:50)

### Visual
- Show cluttered Gmail inbox with 100+ unread emails
- Highlight different types: support requests, sales inquiries, spam
- Show person stressed/overwhelmed at computer

### Script
> "Many teams rely on shared inboxes like support@ or sales@.
>
> People spend hours every day reading and sorting emails, replying to repetitive questions, and manually logging information into spreadsheets.
>
> Important messages get buried. Response times suffer. And there's no structured view of what's actually happening.
>
> I wanted to see how AI agents could turn this messy stream into an automated, structured workflow."

**Duration:** 30 seconds

---

## 🎬 Scene 3: Why Agents? + Architecture (0:50 - 1:30)

### Visual
- Show architecture diagram
- Animate flow: Email → Triage → Classifier → Summarizer → Reply → Logger
- Highlight each agent component

### Script
> "Agents are perfect for this because the workflow has multiple specialized steps.
>
> InboxPilot uses a **multi-agent architecture**:
>
> - A **TriageAgent** orchestrates the overall process
> - A **ClassifierAgent** uses Gemini to assign categories and urgency
> - A **SummarizerAgent** creates summaries and extracts key information
> - A **ReplyAgent** drafts professional responses
> - And a **LoggerAgent** writes everything to Google Sheets
>
> A loop agent continuously fetches new emails from Gmail and passes them through this pipeline.
>
> Everything is powered by Gemini, with custom tools for Gmail and Google Sheets integration."

**Duration:** 40 seconds

---

## 🎬 Scene 4: Live Demo (1:30 - 2:20)

### Visual
- Split screen: Gmail inbox on left, Google Sheet on right
- Show terminal running the agent with logs
- Watch emails appear in the sheet in real-time

### Script
> "Here's a quick demo.
>
> On the left, you can see new emails arriving in the inbox.
>
> The agent fetches unread emails, and for each one:
> - Assigns a category and urgency level
> - Generates a one-line summary
> - Extracts important entities like names, order numbers, and dates
> - Creates a suggested reply
>
> And look at the Google Sheet on the right – it's filling up with structured information in real-time.
>
> Each row contains the timestamp, sender, subject, category, urgency, summary, entities, and the AI-generated reply draft.
>
> This gives the team both **faster triage** and **complete visibility** into inbox activity."

**Duration:** 50 seconds

---

## 🎬 Scene 5: Technology & Impact (2:20 - 2:45)

### Visual
- Show code snippets briefly
- Display metrics: "96% time reduction", "90% faster urgent responses"
- Show tech stack logos: Gemini, ADK, Gmail API, Sheets API

### Script
> "Under the hood, this demonstrates key concepts from the course:
>
> - A **multi-agent system** with specialized agents
> - **Custom tools** for Gmail and Sheets
> - A **long-running loop** for continuous processing
> - **Session management** to prevent duplicate work
> - And **Gemini** powering classification, summarization, and reply generation
>
> In testing, InboxPilot reduced email triage time by **96%** and cut urgent email response times from hours to minutes.
>
> The code is fully open-source on GitHub with complete documentation."

**Duration:** 25 seconds

---

## 🎬 Scene 6: Closing (2:45 - 2:50)

### Visual
- Thank you slide with links:
  - GitHub repo
  - Kaggle profile
  - "Built for Agents Intensive Capstone"

### Script
> "Thanks for watching, and thank you to Kaggle and Google for this amazing learning experience.
>
> Check out the code and documentation in the links below!"

**Duration:** 5 seconds

---

## 📋 Production Notes

### Equipment Needed
- Screen recording software (OBS, Loom, or Zoom)
- Microphone (built-in or USB)
- Video editing software (DaVinci Resolve, iMovie, or Shotcut)

### Recording Tips
1. **Record in 1080p** minimum
2. **Use a quiet room** with minimal background noise
3. **Script timing:** Practice to stay under 3 minutes
4. **B-roll footage:** Record extra shots of the agent running
5. **Text overlays:** Add key points as text on screen
6. **Background music:** Subtle, non-distracting (optional)

### Screen Recording Checklist
- [ ] Clean desktop (close unnecessary apps)
- [ ] Browser tabs organized
- [ ] Terminal font size readable (16pt+)
- [ ] Google Sheet zoomed appropriately
- [ ] Gmail inbox prepared with sample emails
- [ ] Agent running smoothly (test run first)

### Post-Production
- [ ] Add title cards at beginning/end
- [ ] Add text overlays for key stats
- [ ] Color correct video
- [ ] Normalize audio levels
- [ ] Export in 1080p, MP4 format
- [ ] Upload to YouTube (unlisted or public)
- [ ] Add to Kaggle submission

---

## 🎯 Alternative: Slide-Based Presentation

If live demo is difficult:

1. **Slide 1:** Title + Your name
2. **Slide 2:** Problem statement (3 bullet points)
3. **Slide 3:** Architecture diagram with voiceover
4. **Slide 4-6:** Screenshot sequence showing:
   - Raw email
   - Agent processing logs
   - Google Sheet result
5. **Slide 7:** Technology stack + metrics
6. **Slide 8:** Thank you + links

---

## 📝 YouTube Video Description

```
InboxPilot: AI Email Triage & Smart Reply Agent

An AI-powered multi-agent system that automates enterprise email workflows by reading, classifying, summarizing, and drafting replies to business emails.

Built for the Kaggle x Google 5-Day AI Agents Intensive Capstone Project (November 2025).

🔗 Links:
• GitHub: [your-repo-url]
• Kaggle: [your-kaggle-profile]
• Project Documentation: [link]

🏗️ Architecture:
Multi-agent system with:
- TriageAgent (orchestrator)
- ClassifierAgent (categorization)
- SummarizerAgent (entity extraction)
- ReplyAgent (response drafting)
- LoggerAgent (Google Sheets logging)

🛠️ Tech Stack:
- Google Gemini 2.0 Flash
- ADK-Python (Agent Development Kit)
- Gmail API
- Google Sheets API
- Session & state management

📊 Impact:
- 96% reduction in email triage time
- 90% faster urgent email responses
- Complete visibility into inbox activity

#AIAgents #Gemini #Kaggle #EnterpriseAI #EmailAutomation #ADK

Track: Enterprise Agents
```

---

## ✅ Final Checklist

Before uploading:
- [ ] Video is under 3 minutes
- [ ] All sections covered (problem, why agents, architecture, demo, tech, closing)
- [ ] Audio is clear and audible
- [ ] Visuals are readable (no tiny text)
- [ ] Links are ready for description
- [ ] Video is uploaded to YouTube
- [ ] URL is public or unlisted (not private)
- [ ] Added to Kaggle writeup media gallery

---

**Good luck with your video! 🎥✨**
