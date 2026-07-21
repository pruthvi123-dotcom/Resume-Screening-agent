# Quick Start Guide

Get the Resume Screening Agent running in 5 minutes.

## 1. Get API Key (1 min)

Visit: https://console.anthropic.com
- Create free account
- Copy your API key

## 2. Set API Key (1 min)

**Windows PowerShell:**
```powershell
$env:ANTHROPIC_API_KEY = "sk-ant-v5-your-key-here"
```

**Windows Command Prompt:**
```cmd
set ANTHROPIC_API_KEY=sk-ant-v5-your-key-here
```

**macOS/Linux:**
```bash
export ANTHROPIC_API_KEY="sk-ant-v5-your-key-here"
```

## 3. Install Dependencies (2 min)

```bash
pip install -r requirements.txt
```

## 4. Run Agent (1 min)

```bash
python src/agent.py
```

Or with demo explanation:
```bash
python demo.py
```

## 5. View Results

Check `screening_results.json` for full results in JSON format.

## What It Does

1. **Reads** job description from `data/job_descriptions/senior_backend_engineer.txt`
2. **Screens** all resumes in `data/resumes/` folder
3. **Scores** each resume 0-100 against job requirements
4. **Ranks** candidates by relevance
5. **Outputs** JSON with reasoning and recommendations

## Example Output

```
1. Michael Chen - 96/100 - Strong hire
   Strengths: Microservices, Python Expert, Kubernetes
   Required Met: 11/11 | Preferred Met: 8/9

2. John Smith - 85/100 - Consider
   Strengths: Python, AWS, System Design
   Required Met: 10/11 | Preferred Met: 6/9

3. Alex Rodriguez - 62/100 - Consider
   ...
```

## Troubleshooting

**"ANTHROPIC_API_KEY not set"**
→ Set your API key (see step 2)

**"No resume files found"**
→ Add .txt files to `data/resumes/` folder

**"API Error"**
→ Check your API key is valid

## Add More Resumes

1. Add `.txt` file to `data/resumes/`
2. Run `python src/agent.py` again
3. Agent automatically screens new resume

## Full Documentation

See [README.md](README.md) for:
- Architecture & design choices
- How scoring works
- Tradeoffs & limitations
- Future enhancements
- Cost estimates
- Troubleshooting
- Contributing guide

---

**That's it!** Your AI resume screening agent is ready to use.
