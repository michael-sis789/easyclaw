-- 20 Industries Data for EasyClaw
-- Insert this data after creating the tables

-- Industries
INSERT INTO industries (industry_id, industry_name, industry_name_zh, icon, description, recommended_skills) VALUES
('youtuber', 'YouTuber / Content Creator', 'YouTuber / 内容创作者', '🎬', 'Create viral content with AI-powered scripts, voiceovers, and video editing', '["script_voice", "capcut_master", "thumbnail_gen", "seo_optimizer"]'),

('sme_owner', 'SME Business Owner', '中小企业老板', '🏢', 'Automate business operations, accounting, and customer service', '["audit_guard", "cs_bot", "invoice_automation", "market_research"]'),

('cs_manager', 'Customer Service Manager', '客服经理', '💬', '24/7 automated customer support across WhatsApp, Telegram, and Email', '["cs_bot", "ticket_manager", "faq_automation", "sentiment_analyzer"]'),

('trader', 'Stock / Crypto Trader', '股票/加密货币交易员', '📈', 'Real-time market monitoring, news analysis, and trading signals', '["market_monitor", "news_analyzer", "portfolio_tracker", "risk_manager"]'),

('freelancer', 'Freelancer', '自由职业者', '💼', 'Project management, client communication, and invoicing automation', '["project_manager", "client_comm", "invoice_automation", "time_tracker"]'),

('teacher', 'Educator / Teacher', '教育工作者 / 老师', '📚', 'Create lesson plans, quizzes, and automated grading systems', '["lesson_planner", "quiz_gen", "grade_automation", "content_summarizer"]'),

('lawyer', 'Lawyer / Legal Professional', '律师 / 法律专业人士', '⚖️', 'Document review, case research, and contract analysis', '["doc_analyzer", "case_research", "contract_draft", "legal_summarizer"]'),

('doctor', 'Doctor / Healthcare Provider', '医生 / 医疗从业者', '🩺', 'Patient records, medical research, and appointment scheduling', '["patient_manager", "medical_research", "appointment_bot", "report_summarizer"]'),

('realtor', 'Real Estate Agent', '房地产经纪人', '🏠', 'Property listings, client matching, and market analysis', '["listing_manager", "client_matcher", "market_analyzer", "doc_automation"]'),

('marketer', 'Digital Marketer', '数字营销人员', '📢', 'Campaign management, social media automation, and analytics', '["campaign_manager", "social_automation", "seo_optimizer", "analytics_reporter"]'),

('writer', 'Writer / Author', '作家 / 作者', '✍️', 'Content generation, editing, and publishing workflow', '["content_gen", "editor_assistant", "research_helper", "format_converter"]'),

('developer', 'Software Developer', '软件开发人员', '💻', 'Code generation, documentation, and deployment automation', '["code_gen", "doc_writer", "bug_tracker", "deploy_automation"]'),

('hr_manager', 'HR Manager', '人力资源经理', '👥', 'Resume screening, interview scheduling, and employee onboarding', '["resume_screener", "interview_bot", "onboarding_auto", "policy_manager"]'),

('accountant', 'Accountant / Bookkeeper', '会计师 / 记账员', '🧮', 'Automated bookkeeping, tax preparation, and financial reporting', '["audit_guard", "tax_preparer", "report_gen", "reconciliation_auto"]'),

('consultant', 'Business Consultant', '商业顾问', '🎯', 'Research, report generation, and client presentation automation', '["research_pro", "report_gen", "presentation_maker", "data_analyzer"]'),

('event_planner', 'Event Planner', '活动策划师', '🎉', 'Vendor coordination, guest management, and timeline automation', '["vendor_coordinator", "guest_manager", "timeline_bot", "budget_tracker"]'),

('restaurant', 'Restaurant Owner', '餐厅老板', '🍽️', 'Reservation management, menu optimization, and review monitoring', '["reservation_bot", "menu_optimizer", "review_monitor", "inventory_tracker"]'),

('ecommerce', 'E-commerce Seller', '电商卖家', '🛒', 'Product listing, price monitoring, and customer service automation', '["listing_optimizer", "price_monitor", "cs_bot", "inventory_sync"]'),

('fitness_coach', 'Fitness Coach / Trainer', '健身教练', '💪', 'Workout planning, client progress tracking, and nutrition advice', '["workout_planner", "progress_tracker", "nutrition_advisor", "client_comm"]'),

('podcaster', 'Podcaster', '播客主持人', '🎙️', 'Show notes generation, editing assistance, and distribution automation', '["show_notes_gen", "audio_editor", "transcription_auto", "distribution_bot"]');

-- Skills Catalog
INSERT INTO skills (skill_id, skill_name, category, description, industry_tags, install_command, config_template) VALUES
('script_voice', 'Script-to-Voice Generator', 'content', 'Type a topic; Claw writes the script using Kimi, generates a voice, and opens CapCut', '["youtuber", "podcaster", "marketer"]', 'claw skills install script-voice', '{"voice":"zh-CN","style":"conversational"}'),

('capcut_master', 'CapCut Automation', 'media', 'Auto-edit videos with AI-suggested cuts, captions, and transitions', '["youtuber", "marketer", "freelancer"]', 'claw skills install capcut', '{"resolution":"1080p","format":"9:16"}'),

('thumbnail_gen', 'Thumbnail Generator', 'media', 'AI-powered YouTube thumbnail creation with viral headline suggestions', '["youtuber", "marketer"]', 'claw skills install thumbnail-gen', '{"style":"clickbait","count":3}'),

('audit_guard', 'LHDN Tax Audit Guard', 'finance', 'Drag in bank statements; Claw prepares categorized Excel for tax filing', '["sme_owner", "accountant", "freelancer"]', 'claw skills install audit-guard', '{"year":"2026","format":"LHDN"}'),

('cs_bot', 'Multi-Platform CS Bot', 'automation', 'Train on your product PDF; answers customer queries 24/7 on WhatsApp/Telegram/Email', '["sme_owner", "cs_manager", "ecommerce", "restaurant"]', 'claw skills install cs-bot', '{"platforms":["whatsapp","telegram","email"],"language":"zh,en,ms"}'),

('market_monitor', '3% Market Monitor', 'finance', 'Monitor WTI, Gold, BTC, ETH - alerts when 1-hour change exceeds 3%', '["trader", "sme_owner"]', 'claw skills install market-monitor', '{"assets":["BTC","ETH","XAU","WTI"],"threshold":3}'),

('news_analyzer', 'News Intelligence', 'research', 'Auto-fetch Reuters/TechCrunch/CoinDesk news and summarize in Chinese', '["trader", "consultant", "marketer"]', 'claw skills install news-analyzer', '{"sources":["reuters","techcrunch","coindesk"],"language":"zh"}'),

('project_manager', 'Project Auto-Manager', 'automation', 'Track tasks, deadlines, and auto-remind clients of deliverables', '["freelancer", "consultant", "developer"]', 'claw skills install project-manager', '{"reminders":true,"auto_report":true}'),

('invoice_automation', 'Smart Invoicer', 'finance', 'Generate invoices from chat messages, track payments, send reminders', '["freelancer", "sme_owner", "consultant"]', 'claw skills install smart-invoice', '{"currency":"MYR","auto_reminder":true}'),

('lesson_planner', 'Lesson Plan AI', 'content', 'Create structured lesson plans with activities and assessments', '["teacher", "fitness_coach"]', 'claw skills install lesson-planner', '{"grade_level":"auto","subject":"general"}'),

('doc_analyzer', 'Legal Document Analyzer', 'research', 'Review contracts, extract key terms, flag risky clauses', '["lawyer", "consultant", "sme_owner"]', 'claw skills install doc-analyzer', '{"doc_type":"contract","risk_level":"high"}'),

('patient_manager', 'Patient Records Assistant', 'automation', 'Organize patient data, appointment history, and medication tracking', '["doctor", "fitness_coach"]', 'claw skills install patient-manager', '{"privacy":"HIPAA","encryption":true}'),

('listing_manager', 'Property Listing Optimizer', 'automation', 'Auto-generate property descriptions, schedule viewings, match buyers', '["realtor"]', 'claw skills install listing-manager', '{"platforms":["iproperty","propertyguru"]}'),

('social_automation', 'Social Media Auto-Pilot', 'automation', 'Schedule posts, auto-respond to comments, track engagement', '["marketer", "youtuber", "podcaster"]', 'claw skills install social-pilot', '{"platforms":["fb","ig","tt","x"]}'),

('content_gen', 'AI Content Writer', 'content', 'Generate blog posts, articles, and social media content from briefs', '["writer", "marketer", "freelancer"]', 'claw skills install content-writer', '{"tone":"professional","seo":true}'),

('code_gen', 'Code Assistant Pro', 'automation', 'Generate, review, and optimize code; write documentation', '["developer", "freelancer"]', 'claw skills install code-assistant', '{"languages":["python","js","bash"]}'),

('resume_screener', 'Resume AI Screener', 'automation', 'Parse resumes, rank candidates, schedule interviews automatically', '["hr_manager", "sme_owner"]', 'claw skills install resume-screener', '{"criteria":"auto","bias_check":true}'),

('tax_preparer', 'Auto Tax Preparer', 'finance', 'Compile tax documents, calculate deductions, prepare submission', '["accountant", "sme_owner", "freelancer"]', 'claw skills install tax-prep', '{"country":"MY","year":"auto"}'),

('research_pro', 'Deep Research Assistant', 'research', 'Multi-source research with citation generation and report writing', '["consultant", "lawyer", "writer"]', 'claw skills install research-pro', '{"depth":"comprehensive","citations":"APA"}'),

('vendor_coordinator', 'Vendor Coordinator', 'automation', 'Manage vendor communications, contracts, and payment schedules', '["event_planner", "sme_owner"]', 'claw skills install vendor-bot', '{"auto_quote":true,"reminders":true}'),

('reservation_bot', 'Table Reservation Bot', 'automation', 'Handle bookings, send confirmations, manage waitlists via WhatsApp', '["restaurant"]', 'claw skills install reservation-bot', '{"platform":"whatsapp","auto_confirm":true}'),

('price_monitor', 'Competitor Price Monitor', 'research', 'Track competitor prices, alert on changes, suggest repricing', '["ecommerce", "sme_owner"]', 'claw skills install price-monitor', '{"frequency":"hourly","alert_threshold":5}'),

('workout_planner', 'AI Workout Planner', 'content', 'Create personalized workout plans based on goals and progress', '["fitness_coach"]', 'claw skills install workout-planner', '{"type":"personalized","difficulty":"adaptive"}'),

('show_notes_gen', 'Show Notes Generator', 'content', 'Auto-generate episode summaries, timestamps, and key takeaways', '["podcaster", "youtuber"]', 'claw skills install show-notes', '{"format":"detailed","timestamps":true}'),

('seo_optimizer', 'SEO Content Optimizer', 'research', 'Analyze content for SEO, suggest keywords, track rankings', '["marketer", "youtuber", "writer"]', 'claw skills install seo-optimizer', '{"language":"zh,en","auto_suggest":true}'),

('faq_automation', 'FAQ Auto-Builder', 'automation', 'Extract FAQs from documents, auto-update answers, deploy chatbot', '["cs_manager", "sme_owner"]', 'claw skills install faq-builder', '{"sources":["pdf","web"]}'),

('ticket_manager', 'Support Ticket Manager', 'automation', 'Auto-categorize tickets, assign agents, track resolution times', '["cs_manager", "freelancer"]', 'claw skills install ticket-manager', '{"auto_assign":true,"escalation_rules":true}'),

('time_tracker', 'Smart Time Tracker', 'automation', 'Track billable hours, generate timesheets, auto-invoice clients', '["freelancer", "consultant"]', 'claw skills install time-tracker', '{"round_up":15,"auto_invoice":true}'),

('quiz_gen', 'Quiz Generator', 'content', 'Create quizzes from any content, auto-grade, provide feedback', '["teacher", "fitness_coach"]', 'claw skills install quiz-gen', '{"type":"mixed","auto_grade":true}'),

('case_research', 'Legal Case Researcher', 'research', 'Search case law, find precedents, summarize rulings', '["lawyer"]', 'claw skills install case-research', '{"jurisdiction":"MY","depth":"comprehensive"}'),

('medical_research', 'Medical Research Assistant', 'research', 'Search medical literature, summarize studies, check drug interactions', '["doctor"]', 'claw skills install med-research', '{"sources":["pubmed","cochrane"]}'),

('client_matcher', 'Client-Property Matcher', 'automation', 'Match buyers to properties based on preferences, auto-send listings', '["realtor"]', 'claw skills install client-matcher', '{"criteria":"auto","notify":"whatsapp"}'),

('campaign_manager', 'Campaign Auto-Manager', 'automation', 'Plan, execute, and optimize ad campaigns across platforms', '["marketer"]', 'claw skills install campaign-manager', '{"platforms":["meta","google","tt"]}'),

('editor_assistant', 'Editor AI Assistant', 'content', 'Grammar check, style suggestions, readability improvements', '["writer", "marketer"]', 'claw skills install editor-ai', '{"style":"AP","strictness":"medium"}'),

('bug_tracker', 'Bug Tracking Assistant', 'automation', 'Log bugs, prioritize issues, notify developers, track fixes', '["developer"]', 'claw skills install bug-tracker', '{"severity":"auto","notify":"slack"}'),

('interview_bot', 'Interview Scheduler Bot', 'automation', 'Coordinate interview times, send reminders, collect feedback', '["hr_manager"]', 'claw skills install interview-bot', '{"calendar_sync":true,"reminders":true}'),

('report_gen', 'Report Generator', 'content', 'Generate professional reports from data with charts and insights', '["consultant", "accountant", "marketer"]', 'claw skills install report-gen', '{"format":"pdf","charts":true}'),

('timeline_bot', 'Event Timeline Manager', 'automation', 'Create event schedules, send vendor reminders, manage deadlines', '["event_planner"]', 'claw skills install timeline-bot', '{"auto_remind":true,"buffer_time":30}'),

('menu_optimizer', 'Menu Optimizer', 'research', 'Analyze sales data, suggest menu changes, track food costs', '["restaurant"]', 'claw skills install menu-optimizer', '{"track_costs":true,"suggest_specials":true}'),

('inventory_sync', 'Inventory Sync Manager', 'automation', 'Sync inventory across platforms, alert on low stock, auto-reorder', '["ecommerce", "restaurant"]', 'claw skills install inventory-sync', '{"platforms":["shopee","lazada","tiktok"]}'),

('progress_tracker', 'Client Progress Tracker', 'automation', 'Track fitness progress, generate charts, adjust plans automatically', '["fitness_coach"]', 'claw skills install progress-tracker', '{"metrics":["weight","strength","endurance"]}'),

('transcription_auto', 'Audio Transcription', 'media', 'Transribe podcasts/videos to text, generate captions', '["podcaster", "youtuber"]', 'claw skills install transcription', '{"language":"zh,en,ms","accuracy":"high"}'),

('distribution_bot', 'Content Distributor', 'automation', 'Distribute podcasts to all platforms with one click', '["podcaster"]', 'claw skills install distribution-bot', '{"platforms":["spotify","apple","google"]}'),

('presentation_maker', 'Presentation Generator', 'content', 'Create professional slides from outlines or documents', '["consultant", "marketer"]', 'claw skills install presentation-maker', '{"template":"professional","animations":true}'),

('data_analyzer', 'Data Analysis Assistant', 'research', 'Analyze datasets, create visualizations, generate insights', '["consultant", "marketer", "developer"]', 'claw skills install data-analyzer', '{"charts":["auto"],"insights":true}'),

('budget_tracker', 'Event Budget Tracker', 'finance', 'Track event expenses, compare to budget, alert on overspending', '["event_planner"]', 'claw skills install budget-tracker', '{"currency":"MYR","alert_threshold":90}'),

('review_monitor', 'Review Monitor & Responder', 'automation', 'Monitor Google/Food reviews, auto-suggest responses', '["restaurant", "ecommerce"]', 'claw skills install review-monitor', '{"platforms":["google","tripadvisor"],"auto_respond":false}'),

('nutrition_advisor', 'Nutrition AI Advisor', 'content', 'Create meal plans, calculate macros, suggest recipes', '["fitness_coach"]', 'claw skills install nutrition-advisor', '{"diet_type":"flexible","track_macros":true}'),

('grade_automation', 'Auto-Grading System', 'automation', 'Grade assignments automatically, provide feedback, track progress', '["teacher"]', 'claw skills install auto-grader', '{"types":["multiple","essay"]}'),

('contract_draft', 'Contract Drafter', 'content', 'Generate contracts from templates, customize clauses', '["lawyer", "consultant", "freelancer"]', 'claw skills install contract-draft', '{"templates":["service","nda","employment"]}'),

('appointment_bot', 'Appointment Scheduler', 'automation', 'Handle bookings, send reminders, manage calendar', '["doctor", "fitness_coach", "consultant"]', 'claw skills install appointment-bot', '{"platform":"whatsapp","buffer":15}'),

('report_summarizer', 'Medical Report Summarizer', 'research', 'Summarize lengthy medical reports into patient-friendly briefs', '["doctor"]', 'claw skills install report-summarizer', '{"reading_level":"patient"}'),

('onboarding_auto', 'Employee Onboarding', 'automation', 'Automate new hire paperwork, training schedules, IT setup', '["hr_manager", "sme_owner"]', 'claw skills install onboarding-auto', '{"checklist":true,"reminders":true}'),

('reconciliation_auto', 'Bank Reconciliation', 'finance', 'Auto-match transactions, flag discrepancies, generate reports', '["accountant"]', 'claw skills install reconciliation', '{"frequency":"daily","auto_match":true}'),

('analytics_reporter', 'Analytics Auto-Reporter', 'automation', 'Generate weekly/monthly analytics reports with insights', '["marketer", "youtuber"]', 'claw skills install analytics-reporter', '{"frequency":"weekly","platforms":["all"]}'),

('format_converter', 'Document Format Converter', 'automation', 'Convert between docx, pdf, markdown, epub formats', '["writer", "lawyer"]', 'claw skills install format-converter', '{"formats":["docx","pdf","md","epub"]}'),

('deploy_automation', 'Deployment Automation', 'automation', 'Auto-deploy code, run tests, manage CI/CD pipelines', '["developer"]', 'claw skills install deploy-auto', '{"platforms":["netlify","vercel","aws"]}'),

('policy_manager', 'HR Policy Manager', 'automation', 'Manage employee policies, track acknowledgments, update documents', '["hr_manager"]', 'claw skills install policy-manager', '{"version_control":true}'),

('sentiment_analyzer', 'Customer Sentiment Analyzer', 'research', 'Analyze customer messages for sentiment, escalate negative cases', '["cs_manager", "sme_owner"]', 'claw skills install sentiment-analyzer', '{"threshold":-0.5,"escalate":true}'),

('content_summarizer', 'Content Summarizer', 'research', 'Summarize long articles, videos, podcasts into briefs', '["teacher", "consultant", "writer"]', 'claw skills install summarizer', '{"length":"medium","bullets":true}'),

('legal_summarizer', 'Legal Document Summarizer', 'research', 'Summarize case files, contracts, and legal briefs', '["lawyer"]', 'claw skills install legal-summarizer', '{"detail":"high","citations":true}'),

('guest_manager', 'Event Guest Manager', 'automation', 'Track RSVPs, send reminders, manage seating arrangements', '["event_planner", "restaurant"]', 'claw skills install guest-manager', '{"rsvp_tracking":true}'),

('portfolio_tracker', 'Investment Portfolio Tracker', 'finance', 'Track all investments, calculate returns, rebalance suggestions', '["trader"]', 'claw skills install portfolio-tracker', '{"asset_classes":["stocks","crypto","reits"]}'),

('risk_manager', 'Trading Risk Manager', 'finance', 'Monitor position sizes, calculate risk, alert on drawdowns', '["trader"]', 'claw skills install risk-manager', '{"max_drawdown":10,"position_size":true}'),

('client_comm', 'Client Communication Hub', 'automation', 'Centralize all client messages, auto-respond, track history', '["freelancer", "consultant", "developer"]', 'claw skills install client-comm', '{"platforms":["email","wa","tg"]}'),

('doc_automation', 'Document Automation', 'automation', 'Auto-fill forms, generate standard documents from templates', '["realtor", "lawyer", "hr_manager"]', 'claw skills install doc-auto', '{"templates":["auto-fill"]}');
