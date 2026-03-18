# EasyClaw Industry Workflows

Pre-built automation workflows for 20 industries. Each workflow chains multiple skills together to accomplish complex tasks.

## Quick Start

```bash
# List available workflows
python workflow_manager.py list

# Import a workflow
python workflow_manager.py import daily-content-pipeline

# Run a workflow
python workflow_manager.py run daily-content-pipeline

# Show workflow details
python workflow_manager.py info daily-content-pipeline
```

## Available Workflows

### 🎬 YouTuber / Content Creator

#### `daily-content-pipeline`
Complete video creation from topic to published video.

**Steps:**
1. Generate script from topic
2. Create voiceover
3. Generate thumbnail
4. Auto-edit video
5. Optimize SEO
6. Notify completion

**Usage:**
```bash
claw workflow import daily-content-pipeline
claw workflow run daily-content-pipeline --topic "Bitcoin Analysis"
```

---

### 🏢 SME Business Owner

#### `daily-business-digest`
Morning briefing with news, market updates, and business alerts.

**Trigger:** Daily 8AM

**Includes:**
- Business news summary
- Market updates (MYR/USD, Gold, Oil)
- Pending invoices
- Today's reminders

---

### 📈 Stock / Crypto Trader

#### `pre-market-briefing`
Pre-market analysis with overnight changes and alerts.

**Trigger:** Daily 8:30AM (Mon-Fri)

**Includes:**
- Overnight price changes (BTC, ETH, SPX)
- Portfolio status
- Market news
- Risk alerts

---

### 💼 Freelancer

#### `weekly-invoice-run`
Auto-generate and send invoices every Friday.

**Trigger:** Every Friday 4PM

**Includes:**
- Time tracking summary
- Invoice generation per client
- Auto-send via email/WhatsApp
- Payment reminders

---

### 📚 Teacher

#### `weekly-lesson-prep`
Generate next week's lesson plans, materials, and quizzes.

**Trigger:** Every Sunday 8PM

**Includes:**
- 5 lesson plans
- Teaching materials (slides)
- Daily quizzes with answer keys
- Auto-upload to Google Classroom

---

### ⚖️ Lawyer

#### `case-research-assistant`
Research assistant for legal cases.

**Steps:**
1. Analyze case brief
2. Research precedents
3. Summarize relevant cases
4. Generate research memo

---

### 🏠 Real Estate Agent

#### `new-listing-blast`
Full marketing blast for new property listings.

**Steps:**
1. Create listings on multiple platforms
2. Match with potential buyers
3. Create social media posts
4. Alert matched clients via WhatsApp

---

### 🎯 Business Consultant

#### `monthly-client-reports`
Generate comprehensive monthly reports for all clients.

**Trigger:** 1st of every month 9AM

**Includes:**
- Industry research
- Data analysis
- Competitor updates
- Recommendations
- PDF report generation

---

## Workflow Structure

Each workflow is a YAML file with:

```yaml
name: workflow-name
version: "1.0"
industry: industry_name
description: "What this workflow does"
trigger: manual | cron | event

inputs:
  - name: input_name
    type: string | number | select
    required: true/false

steps:
  step_id:
    name: "Step Name"
    skill: skill-name
    action: action_name
    input: {{variable}}
    output: result

on_error:
  action: notification
  message: "Error message"
```

## Creating Custom Workflows

1. Create a new YAML file in `workflows/custom/`
2. Define your steps
3. Test with: `claw workflow run my-workflow --dry-run`
4. Import: `claw workflow import my-workflow`

## Workflow Marketplace

Share your workflows with the community:

```bash
# Export workflow
claw workflow export my-workflow

# Submit to marketplace
claw workflow publish my-workflow
```

## Benefits

- **Save Time:** Automate repetitive tasks
- **Consistency:** Same process every time
- **Scalability:** Handle more clients without more work
- **Error Reduction:** Automated steps don't forget details

## Statistics

Using workflows can save:
- YouTuber: 5 hours/video
- Consultant: 8 hours/report
- Realtor: 3 hours/listing
- Teacher: 4 hours/week

---

## Support

Need help creating a custom workflow? Contact support@easyclaw.it.com
