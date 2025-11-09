#!/bin/bash

# CinemaPipe Pro Setup Script
# Automated installation and configuration

set -e

echo "🎬 CinemaPipe Pro - Setup Script"
echo "================================"
echo ""

# Check if we're in the right directory
if [ ! -f "project.json" ] || [ ! -d "app" ] || [ ! -d "ui" ]; then
    echo "❌ Error: Please run this script from the cinemapipe root directory"
    exit 1
fi

# Check Python version
python_version=$(python3 --version 2>&1 | grep -oP '\d+\.\d+')
if [ -z "$python_version" ]; then
    echo "❌ Python 3 is required but not installed"
    exit 1
fi

echo "✅ Python $python_version detected"
echo ""

# Install system dependencies
echo "📦 Installing system dependencies..."
if command -v apt-get &> /dev/null; then
    sudo apt-get update
    sudo apt-get install -y ffmpeg jq git
elif command -v brew &> /dev/null; then
    brew install ffmpeg jq git
else
    echo "⚠️  Please install ffmpeg, jq, and git manually"
fi

# Install Python dependencies
echo "🐍 Installing Python dependencies..."
pip3 install ffmpeg-python requests

# Download and setup Comet CLI
echo "🔧 Setting up Comet CLI..."
if [ ! -f "comet-cli" ]; then
    wget -q https://dl.comet.perplexity.ai/linux/comet-cli -O comet-cli
    chmod +x comet-cli
    echo "✅ Comet CLI downloaded and configured"
else
    echo "✅ Comet CLI already exists"
fi

# Initialize Git if not already done
if [ ! -d ".git" ]; then
    echo "📁 Initializing Git repository..."
    git init
    echo "✅ Git repository initialized"
else
    echo "✅ Git repository already initialized"
fi

# Create scenes directory
mkdir -p scenes

# Make scripts executable
chmod +x comet-cli
chmod +x app/director.py
chmod +x app/assembler.py

echo ""
echo "🎉 CinemaPipe Pro Setup Complete!"
echo "================================="
echo ""
echo "Next steps:"
echo "1. Create a GitHub repository and push your code:"
echo "   git add ."
echo "   git commit -m 'Initial CinemaPipe setup'"
echo "   git remote add origin https://github.com/YOUR_USERNAME/cinemapipe.git"
echo "   git push -u origin main"
echo ""
echo "2. Configure GitHub Secrets (Settings → Secrets → Actions):"
echo "   - LEO_EMAIL: Your Leonardo.AI email"
echo "   - LEO_PASS: Your Leonardo.AI password"
echo "   - DC_TOKEN: Your Discord token"
echo "   - EL_EMAIL: Your ElevenLabs email"
echo "   - EL_PASS: Your ElevenLabs password"
echo ""
echo "3. Enable GitHub Pages:"
echo "   - Settings → Pages → Source: main branch"
echo ""
echo "4. Edit project.json with your story and push to start production!"
echo ""
echo "📖 See README.md for detailed instructions"