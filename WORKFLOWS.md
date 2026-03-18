# EasyClaw Industry Workflows
# Pre-built automation workflows for 20 industries

## What are Workflows?

Workflows are **pre-configured automation sequences** that chain multiple skills together to accomplish industry-specific tasks.

**Example:** A YouTuber's workflow might be:
1. Input topic → 2. AI writes script → 3. Generate voiceover → 4. Create thumbnail → 5. Upload to YouTube

All in **one click**.

---

## How to Use

### Import a Workflow
```bash
claw workflow import youtuber-content-pipeline
```

### Run a Workflow
```bash
claw workflow run youtuber-content-pipeline --topic "Bitcoin Analysis"
```

---

## Available Workflows by Industry

### 🎬 YouTuber / Content Creator

#### 1. Daily Content Pipeline
**Trigger:** Manual or Scheduled  
**Skills:** Script-to-Voice, CapCut Master, Thumbnail Gen, SEO Optimizer  
**Input:** Topic/Title  
**Output:** Published video with SEO

```yaml
name: daily-content-pipeline
industry: youtuber
steps:
  - skill: script-voice
    input: "{{topic}}"
    output: script, audio_file
  
  - skill: thumbnail-gen
    input: "{{topic}}"
    output: thumbnail_image
  
  - skill: capcut-master
    input: 
      script: "{{script}}"
      audio: "{{audio_file}}"
      thumbnail: "{{thumbnail_image}}"
    output: video_file
  
  - skill: seo-optimizer
    input: "{{topic}}"
    output: title, description, tags
```

#### 2. Trending Topic Hunter
**Trigger:** Daily 9AM  
**Skills:** News Analyzer, Content Gen, Social Automation  
**Action:** Finds trending topics in niche, generates content ideas

---

### 🏢 SME Business Owner

#### 1. Daily Business Digest
**Trigger:** Daily 8AM  
**Skills:** News Analyzer, Market Monitor, Invoice Automation  
**Output:** Email summary of market news + pending invoices + todo list

```yaml
name: daily-business-digest
industry: sme_owner
trigger: cron(0 8 * * *)
steps:
  - skill: news-analyzer
    params:
      sources: [reuters, bloomberg]
      category: business
    output: news_summary
  
  - skill: market-monitor
    params:
      assets: [MYR/USD, GOLD, OIL]
    output: market_update
  
  - skill: invoice-automation
    action: check_pending
    output: pending_invoices
  
  - action: send_email
    template: daily_digest
    data:
      news: "{{news_summary}}"
      market: "{{market_update}}"
      invoices: "{{pending_invoices}}"
```

#### 2. Customer Follow-up Automation
**Trigger:** Daily 5PM  
**Skills:** Client Comm, Invoice Automation  
**Action:** Sends follow-up messages to clients with pending payments

---

### 💬 Customer Service Manager

#### 1. CS Quality Report
**Trigger:** Weekly (Monday 9AM)  
**Skills:** CS Bot, Sentiment Analyzer, Analytics Reporter  
**Output:** Weekly CS performance report

```yaml
name: cs-quality-report
industry: cs_manager
trigger: cron(0 9 * * 1)
steps:
  - skill: sentiment-analyzer
    action: generate_report
    period: last_7_days
    output: sentiment_data
  
  - skill: ticket-manager
    action: metrics
    output: ticket_metrics
  
  - skill: analytics-reporter
    template: cs_weekly_report
    data:
      sentiment: "{{sentiment_data}}"
      tickets: "{{ticket_metrics}}"
    output: report_pdf
  
  - action: send_email
    to: manager@company.com
    attachment: "{{report_pdf}}"
```

---

### 📈 Stock / Crypto Trader

#### 1. Pre-Market Briefing
**Trigger:** Daily 8:30AM (before market open)  
**Skills:** Market Monitor, News Analyzer, Portfolio Tracker  
**Output:** Trading briefing with alerts

```yaml
name: pre-market-briefing
industry: trader
trigger: cron(30 8 * * 1-5)
steps:
  - skill: market-monitor
    action: overnight_changes
    assets: [BTC, ETH, SPX, NDX]
    output: price_changes
  
  - skill: news-analyzer
    sources: [coindesk, bloomberg, reuters]
    keywords: [bitcoin, crypto, fed, inflation]
    output: market_news
  
  - skill: portfolio-tracker
    action: check_alerts
    output: portfolio_alerts
  
  - action: send_whatsapp
    template: morning_briefing
    data:
      changes: "{{price_changes}}"
      news: "{{market_news}}"
      alerts: "{{portfolio_alerts}}"
```

#### 2. Risk Alert System
**Trigger:** Real-time (hourly)  
**Skills:** Risk Manager, Market Monitor  
**Action:** Alerts when portfolio drawdown exceeds threshold

---

### 💼 Freelancer

#### 1. Weekly Invoice Run
**Trigger:** Every Friday 4PM  
**Skills:** Time Tracker, Invoice Automation, Client Comm  
**Action:** Generates and sends invoices for billable hours

```yaml
name: weekly-invoice-run
industry: freelancer
trigger: cron(0 16 * * 5)
steps:
  - skill: time-tracker
    action: generate_timesheet
    period: this_week
    output: timesheet
  
  - skill: invoice-automation
    action: create_invoices
    data: "{{timesheet}}"
    output: invoices
  
  - action: for_each
    items: "{{invoices}}"
    steps:
      - skill: client-comm
        action: send_invoice
        invoice: "{{item}}"
```

---

### 📚 Educator / Teacher

#### 1. Lesson Plan Generator
**Trigger:** Weekly (Sunday 8PM)  
**Skills:** Lesson Planner, Quiz Gen, Content Summarizer  
**Action:** Generates next week's lesson plans and quizzes

```yaml
name: weekly-lesson-prep
industry: teacher
trigger: cron(0 20 * * 0)
steps:
  - skill: lesson-planner
    action: generate_week
    subject: "{{config.subject}}"
    grade: "{{config.grade}}"
    output: lesson_plans
  
  - skill: quiz-gen
    for: each_lesson
    output: quizzes
  
  - action: upload_to
    destination: google_classroom
    files: ["{{lesson_plans}}", "{{quizzes}}"]
```

---

### ⚖️ Lawyer / Legal Professional

#### 1. Case Research Assistant
**Trigger:** Manual  
**Skills:** Case Research, Doc Analyzer, Legal Summarizer  
**Input:** Case file or client brief  
**Output:** Research memo with precedents

```yaml
name: case-research-assistant
industry: lawyer
trigger: manual
steps:
  - input: case_brief_document
  
  - skill: doc-analyzer
    input: "{{case_brief_document}}"
    output: key_issues, legal_questions
  
  - skill: case-research
    query: "{{legal_questions}}"
    jurisdiction: "{{config.jurisdiction}}"
    output: relevant_cases
  
  - skill: legal-summarizer
    input: 
      issues: "{{key_issues}}"
      cases: "{{relevant_cases}}"
    output: research_memo
  
  - action: save_to
    path: "cases/{{case_name}}/research_memo.pdf"
    content: "{{research_memo}}"
```

---

### 🏠 Real Estate Agent

#### 1. New Listing Blast
**Trigger:** Manual (when new property listed)  
**Skills:** Listing Manager, Client Matcher, Social Automation  
**Action:** Creates listing, matches buyers, posts to social media

```yaml
name: new-listing-blast
industry: realtor
trigger: manual
steps:
  - input: property_details
  
  - skill: listing-manager
    action: create_listing
    data: "{{property_details}}"
    platforms: [iproperty, propertyguru]
    output: listing_urls
  
  - skill: client-matcher
    criteria: "{{property_details}}"
    output: matched_clients
  
  - skill: social-automation
    action: post_listing
    listing: "{{property_details}}"
    platforms: [facebook, instagram]
  
  - action: send_whatsapp
    to: "{{matched_clients}}"
    template: new_listing_alert
    property: "{{property_details}}"
```

---

### 🎯 Business Consultant

#### 1. Client Report Generator
**Trigger:** Monthly (1st of month)  
**Skills:** Research Pro, Data Analyzer, Report Gen  
**Action:** Generates comprehensive monthly report for each client

```yaml
name: monthly-client-reports
industry: consultant
trigger: cron(0 9 1 * *)
steps:
  - action: for_each_client
    steps:
      - skill: research-pro
        topic: "{{client.industry}} trends"
        output: industry_research
      
      - skill: data-analyzer
        input: "{{client.data}}"
        output: insights
      
      - skill: report-gen
        template: monthly_consulting_report
        data:
          research: "{{industry_research}}"
          insights: "{{insights}}"
        output: report
      
      - action: send_email
        to: "{{client.email}}"
        attachment: "{{report}}"
```

---

## Workflow Configuration

### Global Config File
`~/.easyclaw/workflows/config.yaml`

```yaml
user_info:
  name: "Your Name"
  email: "your@email.com"
  industry: "sme_owner"
  
defaults:
  email_provider: gmail
  notification_channel: whatsapp
  timezone: "Asia/Kuala_Lumpur"
  
workflow_settings:
  auto_run: true
  notify_on_complete: true
  log_level: info
```

### Running Workflows

```bash
# List available workflows
claw workflow list

# Import a workflow
claw workflow import youtuber-content-pipeline

# Run manually
claw workflow run youtuber-content-pipeline --param topic="AI Trends"

# Schedule a workflow
claw workflow schedule youtuber-content-pipeline --cron "0 9 * * *"

# Check workflow status
claw workflow status

# View logs
claw workflow logs youtuber-content-pipeline
```

---

## Creating Custom Workflows

### Simple Workflow Definition

Create file: `~/.easyclaw/workflows/my-workflow.yaml`

```yaml
name: my-custom-workflow
industry: custom
trigger: manual  # or cron schedule

steps:
  - name: step_1
    skill: skill-name
    input: "{{param1}}"
    output: result1
  
  - name: step_2
    skill: another-skill
    input: "{{result1}}"
    output: final_result
  
  - action: notify
    message: "Workflow complete: {{final_result}}"
```

### Register Custom Workflow

```bash
claw workflow register my-workflow.yaml
```

---

## Workflow Marketplace

Users can share workflows:

```bash
# Share your workflow
claw workflow publish my-workflow

# Browse community workflows
claw workflow marketplace

# Install community workflow
claw workflow install community/best-youtube-workflow
```
