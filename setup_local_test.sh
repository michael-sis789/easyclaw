#!/bin/bash
# EasyClaw Local Testing Guide
# Run this script to set up and test the system locally

echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                                                               ║"
echo "║   🦀 EasyClaw - Local Testing Setup                         ║"
echo "║                                                               ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}Step 1: Checking Python installation...${NC}"
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo -e "${GREEN}✓ Python found: $PYTHON_VERSION${NC}"
else
    echo -e "${YELLOW}✗ Python3 not found. Please install Python 3.8+${NC}"
    echo "  Visit: https://www.python.org/downloads/"
    exit 1
fi

echo ""
echo -e "${BLUE}Step 2: Checking pip installation...${NC}"
if command -v pip3 &> /dev/null; then
    echo -e "${GREEN}✓ pip3 found${NC}"
else
    echo -e "${YELLOW}✗ pip3 not found. Installing...${NC}"
    python3 -m ensurepip --upgrade
fi

echo ""
echo -e "${BLUE}Step 3: Installing required packages...${NC}"
pip3 install flask flask-cors requests
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Packages installed${NC}"
else
    echo -e "${YELLOW}✗ Failed to install packages${NC}"
    exit 1
fi

echo ""
echo -e "${BLUE}Step 4: Setting up database...${NC}"
cd "$(dirname "$0")"
python3 << 'EOF'
import sqlite3
import os

if os.path.exists('easyclaw.db'):
    print("Database already exists. Updating...")
else:
    print("Creating new database...")

conn = sqlite3.connect('easyclaw.db')

# Read and execute schema files
with open('database/schema.sql', 'r') as f:
    conn.executescript(f.read())
    
with open('database/extended_schema.sql', 'r') as f:
    conn.executescript(f.read())
    
with open('database/seed_data.sql', 'r') as f:
    conn.executescript(f.read())

conn.commit()
conn.close()
print("✓ Database ready!")
EOF

echo ""
echo -e "${BLUE}Step 5: Starting EasyClaw server...${NC}"
echo ""
echo -e "${GREEN}===============================================${NC}"
echo -e "${GREEN}  🦀 EasyClaw is starting!${NC}"
echo -e "${GREEN}===============================================${NC}"
echo ""
echo "  📍 Local URL: http://localhost:5000"
echo "  📍 Landing Page: http://localhost:5000/"
echo "  📍 Login Page: http://localhost:5000/login"
echo "  📍 Dashboard: http://localhost:5000/dashboard"
echo ""
echo "  Press Ctrl+C to stop the server"
echo ""
echo -e "${GREEN}===============================================${NC}"
echo ""

# Start the server
python3 backend/server.py
