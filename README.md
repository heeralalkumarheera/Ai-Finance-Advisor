# AI Financial Advisor

## Pre-Requisites (30 Minutes)

### 1) Python Environment Setup

Project developed using Python 3.9 or above.

Create a dedicated virtual environment:

```bash
python -m venv ai_financial_advisor
source ai_financial_advisor/bin/activate   # Mac/Linux
ai_financial_advisor\Scripts\activate      # Windows
```

**Purpose**
- Dependency isolation
- Clean environment management
- Secure configuration

Official Website: https://www.python.org/downloads/

### 2) Streamlit Setup (Interactive Dashboard)

Streamlit is used to build:
- Financial input forms
- AI-generated insights display
- Visual dashboards
- Chatbot interface

Install:

```bash
pip install streamlit
```

Documentation: https://docs.streamlit.io/library/get-started/installation
Tutorial: https://www.youtube.com/watch?v=JwSS70SZdyM

### 3) Google Gemini API Integration

The system integrates Gemini 2.0 Flash to generate AI-powered financial recommendations.

Steps:
- Create account on Google AI Studio
- Generate API Key
- Store securely in .env

Required SDK:

```bash
pip install google-generativeai
```

Gemini SDK: https://pypi.org/project/google-generativeai/
Gemini Docs: https://cloud.google.com/vertex-ai/generative-ai/docs
Google AI Studio: https://aistudio.google.com/

### 4) Environment & Security Configuration

Use python-dotenv to securely manage API keys.

```bash
pip install python-dotenv
```

In .env file:

```
GEMINI_API_KEY=your_api_key_here
```

Copy the example file first:

```bash
copy .env.example .env
```

Reference: https://pypi.org/project/python-dotenv/

### 5) Required Dependencies

All dependencies listed in requirements.txt.

**Core Libraries**
- Streamlit: UI Framework
- Google Generative AI: Gemini Integration
- Python-dotenv: Secure Config
- Pandas & NumPy: Data Processing
- Matplotlib & Seaborn: Visualization

Install all:

```bash
pip install -r requirements.txt
```

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
streamlit run main.py
```

Open the app at http://localhost:8501

## Project Structure

- main.py: Streamlit UI and orchestration
- config.py: Environment and key loading
- ai_advisor.py: Gemini prompts and responses
- finance_analysis.py: Metrics and summaries
- visualization.py: Charts
- utils.py: Formatting helpers
- styles.css: Custom styling

### 6) Development Tools

- Visual Studio Code
- PyCharm Community Edition
- Jupyter Notebook (Optional)

### 7) Optional Learning Resources

- Prompt Engineering Guide
- Streamlit Components Gallery
- Gemini Tutorials
- Matplotlib Documentation
- Pandas Documentation

## Project Flow (1 Hour)

### Milestone 1: Gemini API Infrastructure Initialization

**Activity 1.1: Obtain Google Gemini API Key**
- Create Google AI Studio account
- Generate API key
- Store securely in .env
- Never hardcode API key

**Activity 1.2: Configure Access & Environment**

Install dependencies:

```bash
pip install streamlit google-generativeai python-dotenv pandas matplotlib seaborn numpy
```

In config.py:
- Load API key using dotenv

In ai_advisor.py:
- Initialize model:

```python
model = genai.GenerativeModel("gemini-2.0-flash")
```

**Activity 1.3: Validate Gemini Connectivity**
- Send test prompt
- Verify response
- Confirm permissions in Google Cloud Console

Ensure:
- Budgeting insights work
- Portfolio suggestions work
- Investment advice loads without delay

### Milestone 2: Core Logic Development

**Activity 2.1: Financial Data Analysis (finance_analysis.py)**

This module:
- Processes: Income, Expenses, Debt
- Calculates: Savings Ratio, Debt-to-Income Ratio, Emergency Fund Requirement

Purpose: Convert raw numbers to structured financial metrics for AI.

**Activity 2.2: AI Financial Guidance (ai_advisor.py)**

This is the intelligence engine of the project.

Key Functions:

| Function | Purpose |
| --- | --- |
| generate_financial_advice() | Complete AI-generated advice |
| generate_goal_plan() | Step-by-step goal planning |
| finance_chatbot_response() | Conversational AI responses |

Capabilities:
- Budget optimization
- Debt reduction strategy
- Investment planning
- Retirement planning
- Education fund planning

Outputs:
- Personalized
- Data-driven
- Conversational
- Easy-to-understand

**Activity 2.3: Data Visualization (visualization.py)**

Uses:
- Matplotlib
- Seaborn

Features:
- Pie chart: Income Allocation
- Bar chart: Monthly Savings
- Ratio indicator: Debt-to-Income Health

Purpose: Visual clarity and motivation through progress tracking.

**Activity 2.4: Helper Utilities (utils.py)**

Purpose: Improve output readability.

Functions:

| Function | Description |
| --- | --- |
| split_advice_sections() | Breaks AI response into cards |
| split_goal_sections() | Formats goal strategy cleanly |

Ensures:
- Structured output
- Professional presentation
- Clean UI integration

### Milestone 3: Streamlit UI Implementation

**Activity 3.1: Page Configuration**
- Use `st.set_page_config()`
- Set title, icon, layout
- Create sidebar
- Add "Analyze & Advise" button

**Activity 3.2: Sidebar Input System**

User Inputs:
- Monthly Income
- Expenses
- Savings
- Debt
- Risk Preference
- Financial Goals

System instantly processes data.

**Activity 3.3: Financial Summary & Visualization**

System generates:
- Savings Ratio
- Debt Ratio
- Investment Potential

Display via:
- Metric cards
- Progress bars
- Charts
- AI insights

**Activity 3.4: AI Chatbot**

Features:
- Conversational interaction
- Personalized financial answers
- Real-time AI processing
- Context-aware suggestions
- Powered by Gemini

**Activity 3.5: Goal-Based Planning**

Users can:
- Set Home Goal
- Set Education Fund
- Set Emergency Fund
- Set Investment Target

Gemini generates:
- Budget allocation plan
- Timeline strategy
- Smart investment guidance

### Milestone 4: UI/UX Enhancement

**Activity 4.1: Styling**
- Custom styles.css
- Proper spacing
- Clean layout
- Responsive design
- Professional dashboard look

**Activity 4.2: Dynamic Feedback**

Add:
- `st.success()` for valid output
- `st.warning()` for missing inputs
- `st.error()` for API issue
- `st.spinner()` for processing state

Implement:
- Session state management

**Activity 4.3: Enhanced Output Display**

Organize sections:
- Financial Summary
- AI Recommendations
- Visual Charts
- Goal Plan
- Chatbot
- About Tool Section

### Milestone 5: Testing & Optimization

**Activity 5.1: Front-End Testing**

Test:
- Input forms
- Buttons
- Chatbot
- Charts
- Progress bars

Ensure:
- Real-time updates
- Cross-browser compatibility

**Activity 5.2: Interactive Flow Validation**

Verify:
- Smooth navigation
- Module switching
- Session retention
- Gemini consistency

**Activity 5.3: Performance Optimization**

Ensure:
- API response: 2-4 seconds
- Smooth rendering
- Optimized backend logic
- Stable refresh handling
- Multi-resolution compatibility

## Conclusion

The AI Financial Advisor is a complete AI-powered financial planning system that integrates:
- Financial computation
- AI-driven recommendations
- Data visualization
- Conversational chatbot
- Goal-based planning
- Secure API handling
- Professional UI/UX design

The system successfully transforms raw financial data into:
- Personalized financial insights
- Intelligent investment strategies
- Structured goal-based planning
- Interactive financial education

This project demonstrates practical implementation of:
- Generative AI
- Financial analytics
- Secure API architecture
- Modern dashboard design
- End-to-end full-stack AI integration