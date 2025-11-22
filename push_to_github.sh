#!/bin/bash
# Script to push to GitHub
# Run this script and follow the prompts

echo "=========================================="
echo "Push to GitHub: ma_small_business_research"
echo "=========================================="
echo ""

# Check if repository is ready
if [ ! -d ".git" ]; then
    echo "Error: Not a git repository"
    exit 1
fi

echo "Current status:"
git status --short | head -5
echo ""

echo "Ready to push to: https://github.com/edenhuangSH/ma_small_business_research"
echo ""
echo "Choose authentication method:"
echo "1. Use Personal Access Token (recommended)"
echo "2. Use GitHub CLI (if installed)"
echo "3. Manual push (will prompt for credentials)"
echo ""
read -p "Enter choice (1-3): " choice

case $choice in
    1)
        echo ""
        echo "To use a Personal Access Token:"
        echo "1. Go to: https://github.com/settings/tokens"
        echo "2. Generate new token (classic) with 'repo' scope"
        echo "3. Copy the token"
        echo ""
        read -p "Enter your GitHub Personal Access Token: " token
        if [ ! -z "$token" ]; then
            git push https://${token}@github.com/edenhuangSH/ma_small_business_research.git main
        else
            echo "Token not provided. Exiting."
        fi
        ;;
    2)
        if command -v gh &> /dev/null; then
            gh auth login
            git push -u origin main
        else
            echo "GitHub CLI not installed. Install with: brew install gh"
        fi
        ;;
    3)
        echo "Pushing... (you'll be prompted for username and password/token)"
        git push -u origin main
        ;;
    *)
        echo "Invalid choice"
        exit 1
        ;;
esac

echo ""
echo "Done! Check your repository at:"
echo "https://github.com/edenhuangSH/ma_small_business_research"

