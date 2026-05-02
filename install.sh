#!/bin/bash
# ProMarket v2 — Install Script
# Usage: bash install.sh
# Installs the ProMarket v2 marketing intelligence plugin into Claude Code

set -e

PLUGIN_DIR="$HOME/.claude"
SKILLS_DIR="$PLUGIN_DIR/skills"
AGENTS_DIR="$PLUGIN_DIR/agents"
SCRIPTS_DIR="$PLUGIN_DIR/scripts"
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"

echo ""
echo "╔════════════════════════════════════════════╗"
echo "║     ProMarket v2 — Marketing Intelligence  ║"
echo "║     Claude Code Plugin Installer           ║"
echo "╚════════════════════════════════════════════╝"
echo ""

# Check Claude Code is installed
if ! command -v claude &> /dev/null; then
    echo "⚠️  Claude Code not found in PATH."
    echo "   Install it from: https://claude.ai/download"
    echo "   Then re-run this script."
    exit 1
fi

echo "✅ Claude Code detected"

# Create directories
echo ""
echo "📁 Creating plugin directories..."
mkdir -p "$SKILLS_DIR"
mkdir -p "$AGENTS_DIR"
mkdir -p "$SCRIPTS_DIR"

# Install root orchestrator skill
echo ""
echo "🔧 Installing root orchestrator skill..."
mkdir -p "$SKILLS_DIR/market"
cp "$REPO_DIR/market/SKILL.md" "$SKILLS_DIR/market/SKILL.md"
echo "   ✅ market/SKILL.md"

# Install all 21 specialist skills
echo ""
echo "🔧 Installing 21 specialist skills..."
for skill_dir in "$REPO_DIR/skills"/*/; do
    skill_name=$(basename "$skill_dir")
    mkdir -p "$SKILLS_DIR/$skill_name"
    cp "$skill_dir/SKILL.md" "$SKILLS_DIR/$skill_name/SKILL.md"
    echo "   ✅ $skill_name/SKILL.md"
done

# Install 8 specialist agents
echo ""
echo "🤖 Installing 8 specialist agents..."
for agent_file in "$REPO_DIR/agents"/*.md; do
    agent_name=$(basename "$agent_file")
    cp "$agent_file" "$AGENTS_DIR/$agent_name"
    echo "   ✅ agents/$agent_name"
done

# Install Python scripts
echo ""
echo "🐍 Installing 9 Python scripts..."
for script_file in "$REPO_DIR/scripts"/*.py; do
    script_name=$(basename "$script_file")
    cp "$script_file" "$SCRIPTS_DIR/$script_name"
    chmod +x "$SCRIPTS_DIR/$script_name"
    echo "   ✅ scripts/$script_name"
done

# Check Python 3 available
if command -v python3 &> /dev/null; then
    echo ""
    echo "✅ Python 3 detected: $(python3 --version)"
else
    echo ""
    echo "⚠️  Python 3 not found. Scripts require Python 3.8+."
    echo "   Install from: https://python.org"
fi

# Optional: install reportlab for PDF reports
echo ""
read -p "📄 Install reportlab for PDF reports? (y/N): " install_pdf
if [[ "$install_pdf" == "y" || "$install_pdf" == "Y" ]]; then
    pip3 install reportlab --break-system-packages --quiet && echo "   ✅ reportlab installed" || echo "   ⚠️  reportlab install failed — PDF reports won't work, HTML reports still work"
fi

echo ""
echo "╔════════════════════════════════════════════╗"
echo "║   ✅ ProMarket v2 installed successfully!  ║"
echo "╠════════════════════════════════════════════╣"
echo "║                                            ║"
echo "║  Try it now in Claude Code:                ║"
echo "║                                            ║"
echo "║  /market audit https://yourbusiness.com    ║"
echo "║  /market seo https://yourbusiness.com      ║"
echo "║  /market social clinic                     ║"
echo "║  /market whatsapp lead-nurture             ║"
echo "║                                            ║"
echo "║  Type /market for the full command list.   ║"
echo "╚════════════════════════════════════════════╝"
echo ""
