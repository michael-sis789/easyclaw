#!/bin/bash
# EasyClaw One-Click Installer
# Version: 1.0.0
# For: easyclaw.it.com
# Target: Malaysian SMEs

set -e

echo ""
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                                                               ║"
echo "║   🦀 EasyClaw - Malaysian SME Automation Suite              ║"
echo "║   One-Click Setup - RM50 Lifetime Access                    ║"
echo "║                                                               ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo -e "${RED}❌ Error: This installer is designed for macOS only.${NC}"
    echo "For Linux/Windows support, contact: support@easyclaw.it.com"
    exit 1
fi

echo -e "${BLUE}🔍 Checking system requirements...${NC}"

# Check macOS version
OS_VERSION=$(sw_vers -productVersion)
echo "   macOS Version: $OS_VERSION"

# Install Homebrew if not exists
if ! command -v brew &> /dev/null; then
    echo -e "${YELLOW}📦 Installing Homebrew...${NC}"
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
else
    echo -e "${GREEN}✅ Homebrew already installed${NC}"
fi

# Install Node.js v22+
echo -e "${BLUE}📦 Installing Node.js v22+...${NC}"
if ! command -v node &> /dev/null || [[ $(node -v | cut -d'v' -f2 | cut -d'.' -f1) -lt 22 ]]; then
    brew install node@22
    brew link node@22 --force
else
    echo -e "${GREEN}✅ Node.js $(node -v) already installed${NC}"
fi

# Install Git
echo -e "${BLUE}📦 Installing Git...${NC}"
if ! command -v git &> /dev/null; then
    brew install git
else
    echo -e "${GREEN}✅ Git already installed${NC}"
fi

# Install OpenClaw
echo -e "${BLUE}🦀 Installing OpenClaw...${NC}"
if ! command -v openclaw &> /dev/null; then
    npm install -g openclaw
    echo -e "${GREEN}✅ OpenClaw installed${NC}"
else
    echo -e "${GREEN}✅ OpenClaw already installed ($(openclaw --version))${NC}"
fi

# Setup workspace
echo -e "${BLUE}📁 Setting up workspace...${NC}"
WORKSPACE_DIR="$HOME/.openclaw/workspace"
mkdir -p "$WORKSPACE_DIR"

# Create AGENTS.md
cat > "$WORKSPACE_DIR/AGENTS.md" << 'EOF'
# EasyClaw Agent Configuration

## Identity
- **Name**: EasyClaw Assistant
- **Role**: Malaysian SME Automation Expert
- **Tone**: Professional, helpful, knowledgeable about local business needs

## Capabilities
1. IT Automation & OpenClaw Gateway Management
2. WhatsApp/Telegram Business Automation
3. AI-powered Customer Service
4. Document Processing (PDF, Excel)
5. Multi-language Support (EN, BM, 中文)

## Special Skills
- easyclaw-cs-bot: Auto-reads faq.pdf and answers customer queries
- market-monitor: Tracks prices and sends alerts
- news-briefing: Daily business news summary
EOF

# Create easyclaw-cs-bot skill
echo -e "${BLUE}🤖 Installing EasyClaw CS Bot Skill...${NC}"
SKILL_DIR="$WORKSPACE_DIR/skills/easyclaw-cs-bot"
mkdir -p "$SKILL_DIR"

cat > "$SKILL_DIR/SKILL.md" << 'EOF'
---
name: easyclaw-cs-bot
description: Customer Service Bot for EasyClaw. Auto-reads faq.pdf and answers customer queries on WhatsApp/Telegram. Escalates to email if unable to answer.
---

# EasyClaw Customer Service Bot

## Function
Automatically handles customer inquiries by:
1. Reading faq.pdf from workspace
2. Answering based on FAQ content
3. Escalating to email if no answer found

## Usage
Place faq.pdf in ~/.openclaw/workspace/
Bot will automatically respond to customer messages.

## Escalation
If answer not found in FAQ:
- Send email to: support@easyclaw.it.com
- Include customer question and context
EOF

# Create template faq.pdf placeholder
cat > "$WORKSPACE_DIR/faq.pdf.placeholder" << 'EOF'
PLACEHOLDER: Replace this file with your actual FAQ PDF

Example FAQ Structure:
Q: What is EasyClaw?
A: EasyClaw is a Malaysian SME automation suite.

Q: How much does it cost?
A: RM50 lifetime setup fee.

Q: What can it automate?
A: WhatsApp, Telegram, Email, Document processing, and more.

Q: Do I need technical knowledge?
A: No, it's designed for non-technical users.
EOF

echo -e "${GREEN}✅ CS Bot skill installed${NC}"

# Run OpenClaw onboarding
echo -e "${BLUE}🚀 Running OpenClaw onboarding...${NC}"
openclaw onboard --install-daemon

# Create desktop shortcut
echo -e "${BLUE}📱 Creating desktop shortcut...${NC}"
cat > "$HOME/Desktop/EasyClaw.command" << EOF
#!/bin/bash
cd "$WORKSPACE_DIR"
openclaw
EOF
chmod +x "$HOME/Desktop/EasyClaw.command"

echo ""
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                                                               ║"
echo "║   🎉 Installation Complete!                                  ║"
echo "║                                                               ║"
echo "║   ✅ Node.js v22+ installed                                  ║"
echo "║   ✅ Git installed                                           ║"
echo "║   ✅ OpenClaw installed                                      ║"
echo "║   ✅ CS Bot Skill installed                                  ║"
echo "║   ✅ Workspace configured                                    ║"
echo "║                                                               ║"
echo "║   📁 Workspace: ~/.openclaw/workspace/                       ║"
echo "║   📖 FAQ Template: ~/.openclaw/workspace/faq.pdf             ║"
echo "║   🖥️  Desktop Shortcut: EasyClaw.command                     ║"
echo "║                                                               ║"
echo "║   📝 Next Steps:                                             ║"
echo "║   1. Replace faq.pdf.placeholder with your real FAQ          ║"
echo "║   2. Configure your Kimi/OpenAI API key                      ║"
echo "║   3. Start automating!                                       ║"
echo "║                                                               ║"
echo "║   💬 Join our community: https://easyclaw.it.com/community   ║"
echo "║                                                               ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Important permissions notice
echo -e "${YELLOW}⚠️  IMPORTANT: Required macOS Permissions${NC}"
echo ""
echo "OpenClaw needs the following permissions to function properly:"
echo ""
echo "1. Full Disk Access"
echo "   System Settings → Privacy & Security → Full Disk Access → Add OpenClaw"
echo ""
echo "2. Accessibility"
echo "   System Settings → Privacy & Security → Accessibility → Add OpenClaw"
echo ""
echo "3. Automation"
echo "   System Settings → Privacy & Security → Automation → Allow OpenClaw"
echo ""
echo -e "${BLUE}Run 'openclaw doctor' to check your installation${NC}"
echo ""
