# Q&A Form Templates for EasyClaw

## How It Works

1. User selects industry
2. System loads industry-specific Q&A form
3. User answers questions (10-15 minutes)
4. System generates personalized SOUL.md
5. Claw is trained and ready to use

---

## Form Structure

### Common Questions (All Industries)

```yaml
section: basics
questions:
  - id: user_name
    label: "Your Name"
    type: text
    required: true
    
  - id: email
    label: "Email Address"
    type: email
    required: true
    
  - id: language_preference
    label: "Primary Language"
    type: select
    options:
      - English
      - Chinese (中文)
      - Malay (Bahasa Melayu)
      - Mixed
    required: true
    
  - id: communication_tone
    label: "Communication Style"
    type: radio
    options:
      - value: professional
        label: "Professional & Formal"
      - value: friendly
        label: "Friendly & Casual"
      - value: fun
        label: "Fun & Energetic"
      - value: calm
        label: "Calm & Thoughtful"
```

---

## Industry-Specific Q&A Forms

### YouTuber Q&A (15 questions, ~10 mins)

```yaml
industry: youtuber
time_estimate: "10-15 minutes"

sections:
  - id: channel_basics
    title: "Channel Basics"
    questions:
      - id: channel_name
        label: "Channel Name"
        type: text
        required: true
        
      - id: content_niche
        label: "Content Niche"
        type: select
        options:
          - Tech Reviews
          - Finance/Crypto
          - Education/Tutorials
          - Entertainment
          - Vlogging
          - Gaming
          - Health/Fitness
          - Food/Cooking
          - Travel
          - Other
        required: true
        
      - id: posting_frequency
        label: "Posting Frequency"
        type: select
        options:
          - Daily
          - 3x per week
          - Weekly
          - Bi-weekly
        required: true
        
      - id: video_length
        label: "Average Video Length"
        type: select
        options:
          - Shorts (under 60s)
          - Medium (5-15 min)
          - Long (15-30 min)
          - Deep dive (30+ min)

  - id: content_style
    title: "Content Style"
    questions:
      - id: script_style
        label: "Script Style Preference"
        type: radio
        options:
          - Conversational/casual
          - Professional/educational
          - Entertaining/humorous
          - Story-driven/narrative
          - Fast-paced/energetic
          - Calm/relaxing
          
      - id: voice_preference
        label: "Voice Preference (for AI voiceover)"
        type: select
        options:
          - Male - Professional
          - Male - Casual
          - Female - Professional
          - Female - Casual
          - My own voice (will upload sample)
          
      - id: thumbnail_style
        label: "Thumbnail Style"
        type: image_select
        options:
          - id: clean_minimal
            image: /assets/thumbs/clean.jpg
            label: "Clean & Minimal"
          - id: high_energy
            image: /assets/thumbs/energy.jpg
            label: "High Energy/Clickbait"
          - id: professional
            image: /assets/thumbs/pro.jpg
            label: "Professional/Corporate"
          - id: fun_playful
            image: /assets/thumbs/fun.jpg
            label: "Fun & Playful"
            
  - id: personalization
    title: "Personalization"
    questions:
      - id: writing_sample
        label: "Writing Style Sample"
        type: textarea
        placeholder: "Paste a paragraph from one of your scripts or typical writing..."
        help: "This helps the AI learn your natural writing style"
        
      - id: common_phrases
        label: "Words or Phrases You Use Often"
        type: textarea
        placeholder: "e.g., 'Hey guys', 'Let's dive in', 'Here's the thing'"
        
      - id: words_to_avoid
        label: "Words to NEVER Use"
        type: textarea
        placeholder: "Any words you don't want in your content"
        
      - id: intro_style
        label: "How Do You Usually Start Videos?"
        type: textarea
        placeholder: "e.g., 'What's up everyone, welcome back to...'"
        
      - id: outro_style
        label: "Your Typical Outro/Call-to-Action"
        type: textarea
        placeholder: "e.g., 'If you enjoyed this, hit subscribe and I'll see you in the next one'"

  - id: workflow_preferences
    title: "Workflow Preferences"
    questions:
      - id: auto_script
        label: "Auto-generate scripts?"
        type: toggle
        default: true
        
      - id: auto_thumbnail
        label: "Auto-create thumbnails?"
        type: toggle
        default: true
        
      - id: editing_style
        label: "Preferred Editing Style"
        type: select
        options:
          - Fast-paced with many cuts
          - Smooth with flowing transitions
          - Minimal editing (raw feel)
          - Highly produced with effects
          
      - id: platforms
        label: "Platforms to Publish To"
        type: multiselect
        options:
          - YouTube
          - TikTok
          - Instagram Reels
          - Facebook
          - Twitter/X

  - id: engagement
    title: "Engagement Settings"
    questions:
      - id: auto_respond_comments
        label: "Auto-respond to comments?"
        type: toggle
        default: true
        
      - id: comment_tone
        label: "Comment Response Tone"
        type: radio
        options:
          - Friendly and casual
          - Professional
          - Humorous
          - Brief and minimal
          
      - id: ask_subscribe
        label: "Should Claw ask viewers to subscribe?"
        type: toggle
        default: true
```

### SME Owner Q&A (18 questions, ~15 mins)

```yaml
industry: sme_owner
time_estimate: "15-20 minutes"

sections:
  - id: business_basics
    title: "Business Information"
    questions:
      - id: business_name
        label: "Business Name"
        type: text
        required: true
        
      - id: business_type
        label: "Industry Type"
        type: select
        options:
          - Retail/Shop
          - Food & Beverage
          - Services (Consulting/Agency)
          - E-commerce
          - Manufacturing
          - Tech/SaaS
          - Healthcare
          - Education/Training
          - Real Estate
          - Other
        required: true
        
      - id: business_size
        label: "Business Size"
        type: radio
        options:
          - Solo entrepreneur
          - 2-5 employees
          - 6-20 employees
          - 21-50 employees
          - 50+ employees
          
      - id: years_operating
        label: "Years in Business"
        type: select
        options:
          - Less than 1 year
          - 1-3 years
          - 3-5 years
          - 5-10 years
          - 10+ years

  - id: pain_points
    title: "Daily Operations"
    questions:
      - id: main_challenges
        label: "Biggest Time Wasters (select up to 3)"
        type: multiselect
        max_select: 3
        options:
          - Answering repetitive customer questions
          - Processing orders/invoices
          - Managing appointments
          - Social media posting
          - Email management
          - Following up on payments
          - Market research
          - Content creation
          - Data entry
          
      - id: hours_admin
        label: "Hours spent on admin per day"
        type: select
        options:
          - Less than 1 hour
          - 1-2 hours
          - 2-4 hours
          - 4-6 hours
          - 6+ hours

  - id: customer_service
    title: "Customer Service"
    questions:
      - id: typical_questions
        label: "What are your most common customer questions?"
        type: textarea
        placeholder: "e.g., What are your operating hours? Do you deliver? How much is shipping?"
        
      - id: cs_tone
        label: "Customer Service Tone"
        type: radio
        options:
          - Very professional and formal
          - Friendly but professional
          - Casual and conversational
          - Fun and playful
          - Warm and caring
          
      - id: response_time
        label: "Expected Response Time"
        type: select
        options:
          - Within 1 hour
          - Within 4 hours
          - Same day
          - Within 24 hours
          - 
      - id: escalation_trigger
        label: "When should Claw escalate to you?"
        type: multiselect
        options:
          - Angry customer detected
          - Refund request
          - Complaint about service
          - Complex technical question
          - Pricing negotiation
          - Partnership inquiry
          - Legal question
          - Always ask me first

  - id: brand_voice
    title: "Brand Personality"
    questions:
      - id: company_values
        label: "Company Values"
        type: textarea
        placeholder: "What does your business stand for?"
        
      - id: unique_points
        label: "What makes your business special?"
        type: textarea
        placeholder: "Why do customers choose you over competitors?"
        
      - id: slogan
        label: "Tagline or Slogan (if any)"
        type: text
        
      - id: local_slang
        label: "Communication Style"
        type: checkbox
        options:
          - id: use_lah
            label: "Use local expressions (lah, mah, etc.)"
          - id: avoid_jargon
            label: "Avoid technical jargon"
          - id: use_emojis
            label: "Use emojis in messages"

  - id: operations
    title: "Operational Details"
    questions:
      - id: business_hours
        label: "Business Hours"
        type: text
        placeholder: "e.g., Mon-Sat 9AM-6PM, Closed Sunday"
        
      - id: contact_info
        label: "Contact Information to Share"
        type: textarea
        placeholder: "Phone, WhatsApp, email, address, social media"
        
      - id: payment_methods
        label: "Accepted Payment Methods"
        type: multiselect
        options:
          - Cash
          - Bank Transfer
          - Credit Card
          - Touch 'n Go
          - GrabPay
          - Boost
          - FPX Online Banking
```

---

## Form Rendering

### Progressive Form
- Show one section at a time
- Progress bar at top
- Save progress automatically
- Can resume later

### Smart Defaults
- Pre-fill based on industry selection
- Suggest common answers
- Show examples

### Validation
- Real-time validation
- Helpful error messages
- Required field indicators

### Preview
- Before submitting, show summary
- Allow editing
- Show estimated Claw personality preview

---

## Form Submission

### What Happens After Submit:

1. **Generate SOUL.md**
   - Parse all answers
   - Fill in SOUL template
   - Create personalized configuration

2. **Generate Skill Config**
   - Enable/disable skills based on needs
   - Configure skill parameters

3. **Generate Workflow Config**
   - Set up recommended workflows
   - Configure triggers and schedules

4. **Create Install Package**
   - Bundle SOUL + Configs
   - Generate unique token
   - Send to user

5. **Send Confirmation**
   - Email with configuration summary
   - Link to dashboard
   - Installation instructions

---

## Example Generated Output

### From YouTuber Q&A:

**Input:**
- Channel: Tech With Ali
- Niche: Tech Reviews
- Style: Conversational/casual
- Common phrases: "Hey guys", "Here's the thing", "Let's dive in"

**Generated SOUL excerpt:**
```markdown
## Communication Style

**Tone:** Conversational and casual, like talking to a friend

**Common Openings:**
- "Hey guys, Ali here..."
- "Here's the thing..."
- "Let's dive right in..."

**Writing Characteristics:**
- Short, punchy sentences
- Asks rhetorical questions
- Uses "we" and "you" to include audience
- Occasional tech puns

**Avoid:**
- Overly formal language
- Jargon without explanation
- Long, complex paragraphs
```

---

## Benefits of Q&A System

1. **Personalization** - Each Claw is unique
2. **User Investment** - Time spent = higher retention
3. **Clear Expectations** - Users know what they're getting
4. **Better Results** - Trained on actual user preferences
5. **Upsell Opportunity** - "Add another industry for just RM20"
