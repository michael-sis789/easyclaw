#!/bin/bash
# EasyClaw GitHub + Netlify Deployment Script
# Run this after creating GitHub repository

echo "🦀 EasyClaw Deployment to GitHub + Netlify"
echo "=========================================="
echo ""

# Check if GitHub repo exists
read -p "Have you created the GitHub repository 'easyclaw'? (y/n): " repo_created

if [ "$repo_created" != "y" ]; then
    echo ""
    echo "⚠️  Please create the GitHub repository first:"
    echo ""
    echo "1. Go to https://github.com/new"
    echo "2. Repository name: easyclaw"
    echo "3. Make it Public or Private"
    echo "4. Do NOT initialize with README (we already have one)"
    echo "5. Click 'Create repository'"
    echo ""
    echo "Then run this script again."
    exit 1
fi

echo ""
echo "Step 1: Configuring Git..."
git config user.email "mic78ai@gmail.com"
git config user.name "EasyClaw"

echo ""
echo "Step 2: Adding GitHub remote..."
git remote add origin https://github.com/mic78ai/easyclaw.git 2>/dev/null || echo "Remote already exists"

echo ""
echo "Step 3: Pushing to GitHub..."
git branch -M main
git push -u origin main

echo ""
echo "✅ Code pushed to GitHub!"
echo ""
echo "Next steps:"
echo ""
echo "1. Go to https://app.netlify.com"
echo "2. Login with mic78ai@gmail.com"
echo "3. Click 'Add new site' → 'Import an existing project'"
echo "4. Choose GitHub → Select 'easyclaw' repository"
echo "5. Build settings:"
echo "   - Build command: (leave empty)"
echo "   - Publish directory: ."
echo "6. Click 'Deploy site'"
echo ""
echo "Your site will be live at: https://easyclaw.netlify.app"
echo ""

read -p "Press Enter to open Netlify..."
open https://app.netlify.com
