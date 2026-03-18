# EasyClaw Industry Selection & Customization System

## Business Model

### Pricing Structure
- **Base Package**: RM50 (1 Industry + Basic Skills)
- **Additional Industries**: RM20 each
- **Maximum**: All 20 industries for RM50 + (19 × RM20) = RM430

### User Flow

```
Landing Page (See All Industries Preview)
    ↓
Select Primary Industry
    ↓
Payment (RM50)
    ↓
Industry Customization Q&A Form
    ↓
Generate Personalized Claw Configuration
    ↓
Install & Train
    ↓
Dashboard (Can Add More Industries +RM20)
```

---

## Landing Page - Industry Preview Cards

Each industry shows on main page with:
- Icon & Name
- One-liner value proposition
- "Preview" button (opens modal with details)
- 3 key features teaser

---

## Industry Detail Pages

### Content Structure per Industry:

#### 1. **Hero Section**
- Industry name & icon
- Tagline (value proposition)
- "Select This Industry" CTA

#### 2. **What You Get**
- List of included skills (free)
- Recommended workflows
- Sample use cases

#### 3. **How It Works**
- Step-by-step process
- Screenshots/diagrams
- Time savings calculator

#### 4. **Customization Options**
- What can be personalized
- Q&A form preview
- Sample SOUL configuration

#### 5. **Training Your Claw**
- How the Q&A works
- What data to prepare
- Example configurations

---

## Post-Payment Flow

### Step 1: Industry Selection
```
[Industry Selection Page]

"Choose Your Primary Industry"

[Industry Cards - All 20]
☑️ YouTuber     ☐ SME Owner    ☐ Trader
☐ Freelancer   ☐ Teacher      ☐ Lawyer
... (all 20)

[Continue with Selected Industry]
```

### Step 2: Customization Q&A Form

**Dynamic form based on selected industry**

#### Example: YouTuber Q&A Form

```yaml
Section 1: Channel Basics
- Channel name: [text input]
- Content niche: [dropdown]
  - Tech Reviews
  - Finance/Crypto
  - Education
  - Entertainment
  - Vlogging
  - Gaming
  - Other
- Posting frequency: [dropdown]
  - Daily
  - 3x per week
  - Weekly
  - Bi-weekly
- Average video length: [dropdown]
  - Shorts (under 60s)
  - Medium (5-15 min)
  - Long (15-30 min)
  - Deep dive (30+ min)

Section 2: Content Style
- Script style preference: [radio]
  - Conversational/casual
  - Professional/educational
  - Entertaining/humorous
  - Story-driven
- Voice preference: [dropdown]
  - Male - Professional
  - Male - Casual
  - Female - Professional
  - Female - Casual
  - My own voice (upload sample)
- Thumbnail style: [image selection]
  - Clean/minimal
  - Clickbait/high energy
  - Professional/corporate
  - Fun/playful

Section 3: Workflow Preferences
- Auto-generate scripts? [yes/no]
- Auto-create thumbnails? [yes/no]
- Preferred editing style: [dropdown]
  - Fast-paced/many cuts
  - Smooth/flowing
  - Minimal editing
- Platforms to publish: [checkboxes]
  - YouTube
  - TikTok
  - Instagram Reels
  - Facebook

Section 4: Personalization
- Your writing style sample: [textarea]
  "Paste a paragraph of your typical writing/script"
- Words/phrases you use often: [textarea]
- Words to avoid: [textarea]
- Your intro style: [textarea]
  "How do you usually start videos?"
- Your outro/call-to-action: [textarea]

Section 5: Advanced Settings
- Auto-respond to comments? [yes/no]
- Comment response style: [radio]
  - Friendly/casual
  - Professional
  - Humorous
  - Minimal
- Should Claw ask viewers to subscribe? [yes/no]
```

#### Example: SME Owner Q&A Form

```yaml
Section 1: Business Basics
- Business name: [text]
- Industry type: [dropdown]
  - Retail
  - Food & Beverage
  - Services
  - Manufacturing
  - Tech/SaaS
  - Consulting
  - Other
- Business size: [radio]
  - Solo entrepreneur
  - 2-5 employees
  - 6-20 employees
  - 21-50 employees
- Years in business: [dropdown]

Section 2: Daily Operations
- Main pain points: [checkboxes]
  - Customer service overwhelm
  - Invoice/payment tracking
  - Social media management
  - Email overwhelm
  - Appointment scheduling
  - Market research
  - Content creation
- Hours spent on admin per day: [dropdown]
- Preferred communication: [radio]
  - WhatsApp
  - Email
  - Both

Section 3: Customer Service
- Typical customer questions: [textarea]
- Tone for customer replies: [radio]
  - Professional/formal
  - Friendly/casual
  - Fun/playful
- Response time expectation: [dropdown]
  - Within 1 hour
  - Within 4 hours
  - Same day
- Auto-escalation threshold: [radio]
  - Angry customer detected
  - Complex question
  - Always ask me first

Section 4: Business Personality
- Company values: [textarea]
- Brand voice description: [textarea]
  "How would you describe your brand personality?"
- Slogan/tagline: [text]
- Things that make your business unique: [textarea]
```

---

## Generated Claw Configuration

Based on Q&A answers, generate custom:

### 1. **SOUL.md** (Personality & Boundaries)

```markdown
# SOUL.md - [Industry] Claw Configuration

## Identity
- **Industry**: [Selected Industry]
- **User**: [Business/Channel Name]
- **Style**: [Selected Style]

## Communication Style
- **Tone**: [Friendly/Professional/Casual/etc]
- **Language**: [EN/CN/MS/Mixed]
- **Formality**: [1-10 scale]

## Domain Expertise
[Auto-generated based on industry + Q&A]

## Boundaries
- Will NOT do: [list]
- Will ALWAYS do: [list]
- Escalation triggers: [list]

## Personal Touches
[From Q&A - user's unique phrases, style, preferences]

## Response Templates
[Auto-generated templates based on style]
```

### 2. **SKILL_CONFIG.yaml**

Pre-configured skills with user's preferences:

```yaml
skills:
  script-voice:
    enabled: true
    config:
      style: "{{qa.script_style}}"
      word_count: "{{qa.video_length | to_word_count}}"
      voice: "{{qa.voice_preference}}"
      
  cs-bot:
    enabled: "{{qa.auto_respond}}"
    config:
      tone: "{{qa.cs_tone}}"
      escalation_keywords: ["angry", "refund", "complaint", "manager"]
      auto_reply_hours: "{{qa.response_time}}"
```

### 3. **WORKFLOW_CONFIG.yaml**

```yaml
workflows:
  enabled:
    - "{{industry}}-{{primary_workflow}}"
    
  {{industry}}-{{primary_workflow}}:
    trigger: "{{qa.frequency}}"
    steps_customized: true
    preferences:
      # Injected from Q&A
```

---

## Add More Industries (Post-Purchase)

### Dashboard UI:

```
[Your Industries]
┌─────────────────────────────────────┐
│ 🎬 YouTuber (Active)                │
│ ✓ Daily Content Pipeline            │
│ ✓ Script-to-Voice                   │
│ ✓ Thumbnail Generator               │
│                                     │
│ [Configure] [Pause] [Delete]        │
└─────────────────────────────────────┘

[Available Industries - RM20 each]
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│   🏢 SME    │ │   📈 Trader │ │   💼 Free   │
│    Owner    │ │             │ │   lancer    │
│             │ │             │ │             │
│ [+ Add      │ │ [+ Add      │ │ [+ Add      │
│  RM20]      │ │  RM20]      │ │  RM20]      │
└─────────────┘ └─────────────┘ └─────────────┘

[Bundle Offer: Add 3 more for RM50 (Save RM10)]
```

---

## Industry Detail Pages (For Landing)

### Template Structure:

#### YouTuber Example:

```
┌────────────────────────────────────────────┐
│ 🎬 YouTuber / Content Creator              │
│                                            │
│ "Create viral content on autopilot"        │
│                                            │
│ [Select This Industry]                     │
└────────────────────────────────────────────┘

What You Get:
✓ Script-to-Voice - AI writes scripts & generates voiceovers
✓ CapCut Master - Auto-edit videos with your style
✓ Thumbnail Gen - Create viral thumbnails
✓ SEO Optimizer - Auto-optimize titles & descriptions
✓ Comment Responder - Auto-reply to comments

Sample Workflows:
• Daily Content Pipeline (Topic → Published video in 1 click)
• Trending Topic Hunter (Auto-find viral topics)
• Comment Engagement Bot (24/7 community management)

Time Savings: 5+ hours per video

See Full Details →
```

---

## Technical Implementation

### Database Schema Addition:

```sql
-- User Industry Selections
CREATE TABLE user_industries (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    industry_id TEXT,
    is_primary BOOLEAN,
    purchase_price DECIMAL(10,2),
    qa_config JSON,  -- Store Q&A answers
    soul_config TEXT, -- Generated SOUL.md
    skill_config JSON, -- Generated skill config
    created_at DATETIME
);

-- Industry Q&A Templates
CREATE TABLE industry_qa_templates (
    id INTEGER PRIMARY KEY,
    industry_id TEXT,
    section_name TEXT,
    questions JSON,
    order_index INTEGER
);
```

### API Endpoints:

```
POST /api/industry/select
  body: { industry_id, is_primary }

POST /api/industry/configure
  body: { industry_id, qa_answers }

POST /api/industry/add
  body: { industry_id, payment_confirmed }

GET /api/industry/{id}/preview
  returns: Industry details, features, sample workflows
```

---

## Marketing Copy Examples

### Landing Page Headline:
"Choose Your Industry, Train Your AI, Automate Your Work"

### Value Props:
- "RM50 for your first industry"
- "RM20 to add any additional industry"
- "Each Claw is trained specifically for YOUR style"
- "Not generic AI - YOUR personalized automation assistant"

### Industry Preview Card Example:
```
┌─────────────────────────────┐
│ 🎬 YouTuber                 │
│                             │
│ Content creation on         │
│ autopilot                   │
│                             │
│ • Auto-script writing       │
│ • Voice generation          │
│ • Thumbnail creation        │
│ • Auto-editing              │
│                             │
│ [Preview] [Select]          │
└─────────────────────────────┘
```

---

## User Training Flow

### Phase 1: Initial Setup (Day 1)
1. Select industry
2. Complete Q&A form (10-15 mins)
3. System generates custom SOUL.md
4. User reviews & approves
5. Install with personalized config

### Phase 2: Training Period (Week 1)
- Claw observes user's corrections
- Learns from feedback
- Weekly refinement suggestions

### Phase 3: Full Automation (Week 2+)
- Claw operates autonomously
- User only intervenes for escalations
- Monthly performance review

---

This system makes EasyClaw:
1. **More valuable** - Personalized, not generic
2. **More profitable** - Add-on revenue from extra industries
3. **More engaging** - Users invest time in setup = higher retention
4. **More differentiated** - Each user's Claw is unique
