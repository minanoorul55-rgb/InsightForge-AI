# InsightForge AI

**AI-Powered Multi-Agent Data Analytics Platform**

InsightForge AI is an intelligent data analytics platform built using Python and Streamlit. It uses a multi-agent architecture to transform uploaded datasets into meaningful insights through automated analysis and interactive visualizations.

## Key Features

- **Interactive Dashboard:** Business KPIs, automated insights, and dataset health monitoring.
- **Dataset Explorer:** Search, filtering, sorting, and CSV downloads.
- **Visual Analytics:** Interactive charts and statistical visualizations.
- **AI Data Assistant:** Ask questions about your dataset using natural language.
- **Multi-Agent Architecture:** Planner, Coder, Reviewer, and Executor agents collaborate to process analytical requests.
- **Agent Monitor:** Inspect agent activity, validation reports, and execution history.

## Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Git and GitHub

## Architecture

1. **Planner Agent** – Understands the analytical question and creates an execution plan.
2. **Coder Agent** – Generates Python code based on the execution plan.
3. **Reviewer Agent** – Validates the generated code using syntax and operation checks.
4. **Executor Agent** – Performs the approved analytical operation using Pandas and returns structured results.

## Installation

```bash
git clone https://github.com/minanoorul55-rgb/InsightForge-AI.git
cd InsightForge-AI
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure

```text
InsightForge-AI/
├── agents/
│   ├── planner.py
│   ├── coder.py
│   ├── reviewer.py
│   └── executor.py
├── evaluation/
├── .streamlit/
├── app.py
├── requirements.txt
├── .gitignore
├── single_agent.py
└── test_executor.py
```

## Project Status

Core application development and functional testing completed. Deployment preparation is in progress.
## Live Demo

[Launch InsightForge AI](https://insightforge-ai-sahoudufjn2oyh8pzkvjlk.streamlit.app/)



## Author

**Noorul Mina**
