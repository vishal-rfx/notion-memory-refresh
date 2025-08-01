# Notion Memory Refresh

An Agentic system that automatically selects random Notion pages, summarizes their content using Notion's MCP server, and emails you daily summaries for knowledge retention and review.

## Overview

This project uses a multi-agent AI system to help you stay on top of your Notion knowledge base by:

1. **Randomly selecting** a page from your Notion workspace
2. **Summarizing** the page content using AI (100-150 words)
3. **Formatting** the summary into a clean HTML email
4. **Sending** the formatted summary to your email for daily review

## Features

- **Multi-Agent Architecture**: Uses specialized AI agents for different tasks (summarization, email formatting, sending)
- **Notion Integration**: Connects to your Notion workspace via MCP (Model Context Protocol)
- **Input Validation**: Ensures valid Notion page IDs are processed
- **HTML Email Formatting**: Creates well-formatted emails for better readability
- **Automated Workflow**: Runs the entire process from page selection to email delivery

## Architecture

The system consists of several specialized agents:

- **Summarizer Agent**: Reads and summarizes Notion page content
- **Email Formatter Agent**: Converts summaries into HTML email format
- **Email Sender Agent**: Handles email delivery
- **Input Guardrail Agent**: Validates page IDs before processing

## Prerequisites

- Python 3.12+
- Notion API access
- Gmail account for sending emails
- Node.js (for MCP server)

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd notion-memory-refresh
```

2. Install dependencies using uv:

```bash
uv sync
```

3. Set up environment variables by creating a `.env` file:

```env
MODEL=gpt-4o-mini  # or your preferred OpenAI model
NOTION_API_KEY=your_notion_api_key
SENDER_EMAIL=your_gmail@gmail.com
RECEIVER_EMAIL=recipient@gmail.com
SENDER_PASSWORD=your_app_password  # Gmail app specific password
```

## Configuration

### Notion Setup

1. Create a Notion integration at https://www.notion.so/my-integrations
2. Copy the API key to your `.env` file
3. Share your Notion pages/databases with the integration

## Usage

Run the application:

```bash
python main.py
```

The system will:

1. Connect to your Notion workspace
2. Select a random page
3. Summarize its content
4. Format and send an email summary

## Example Output

Here's an example of what the generated email summary looks like:

![Notion Summary Email Example](output/email_output.png)

The email includes:

- **Title**: Clear identification of the source Notion page
- **Summary**: Concise 100-150 word summary of the page content
- **Key Points**: Bulleted list of main concepts and techniques
- **Professional Formatting**: Clean HTML layout with proper styling
- **Bot Attribution**: Clear indication that it's an automated summary

## Project Structure

```
notion-memory-refresh/
├── main.py                 # Main application entry point
├── agentic_tools/          # AI agent tools and functions
│   └── tools.py           # Email and guardrail tools
├── models/                 # Pydantic data models
│   └── models.py          # PageIDCheckInput and EmailModel
├── utils/                  # Utility functions
│   ├── notion_manager.py  # Notion API wrapper
│   └── utils.py           # Instruction constants
├── instructions/           # AI agent instructions
│   ├── summarizer.txt     # Summarizer agent instructions
│   ├── email_sender.txt   # Email sender agent instructions
│   ├── html_email_formatter.txt  # HTML formatter instructions
│   ├── input_gaurdrail.txt       # Input validation instructions
│   └── user_input.txt     # User input template
└── pyproject.toml         # Project dependencies
```
