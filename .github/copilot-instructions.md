# AI Resume Screening Agent - Project Instructions

## Project Overview
Resume Screening Agent that uses Claude AI to score and rank resumes against job descriptions. This is an intermediate-level AI agent project for a 24-hour coding challenge.

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Get Anthropic API Key
- Visit https://console.anthropic.com
- Create account and get API key
- Set environment variable: `$env:ANTHROPIC_API_KEY = "your-key"`

### 3. Run Agent
```bash
python src/agent.py
```

## Project Structure
```
.
├── data/
│   ├── resumes/                    # 5 sample candidates
│   └── job_descriptions/           # Job posting
├── src/
│   └── agent.py                    # Main agent (400 lines)
├── demo.py                         # Demo script with explanations
├── requirements.txt                # Dependencies
└── README.md                       # Full documentation
```

## Key Features
✓ Parses and extracts resume information  
✓ Scores resumes using NLP similarity  
✓ Ranks candidates 0-100 by fit  
✓ Processes 10+ resumes in single run  
✓ Outputs JSON with reasoning  
✓ Provides hiring recommendations  

## Design Approach

### Scoring Method
Uses Claude 3.5 Sonnet to:
1. Extract skills, experience, education from resumes
2. Compare against job requirements (required/preferred/nice-to-have)
3. Calculate relevance score 0-100
4. Provide strengths, gaps, and recommendation

### Tradeoffs
- **LLM Reasoning** (chosen) vs. Vector Similarity
  - Better: Contextual understanding, business reasoning
  - Cost: Slower, requires API calls per resume
  - Could optimize: Hybrid approach with embeddings for initial ranking

- **Text Files** (chosen) vs. PDF/DOCX
  - Better: Simple, immediate
  - Future: Add PyPDF2/python-docx for real-world resumes

- **Single Model** vs. Multi-model Ensemble
  - Better: Simpler, faster
  - Cost: Less robust
  - Could add: Multiple LLMs for tied scores

## Sample Output
```
1. Michael Chen - 96/100 - Strong hire
   Strengths: Microservices, Python Expert, Kubernetes
   Required Met: 11/11 | Preferred Met: 8/9

2. John Smith - 85/100 - Consider
   Strengths: Python, AWS, System Design
   Required Met: 10/11 | Preferred Met: 6/9

3. Alex Rodriguez - 62/100 - Consider
   Strengths: Python, PostgreSQL, Docker
   Required Met: 7/11 | Preferred Met: 2/9
```

## Files Included

### Agent Files
- `src/agent.py` - Main screening agent (400 lines)
- `demo.py` - Demo with explanations

### Sample Data
- `data/job_descriptions/senior_backend_engineer.txt` - Job posting
- `data/resumes/candidate_*.txt` - 5 diverse candidates

### Configuration
- `requirements.txt` - Dependencies (anthropic, python-docx, PyPDF2)
- `.env.example` - Template for API key
- `README.md` - Full documentation with troubleshooting

## How to Extend

### Add More Resumes
1. Create `.txt` file in `data/resumes/`
2. Run agent - automatically screens new resumes

### Add New Job Descriptions
1. Create `.txt` in `data/job_descriptions/`
2. Update job_description_path in agent.py
3. Run agent

### Parse PDF/DOCX
1. Uncomment PyPDF2/python-docx imports
2. Add parsing functions
3. Support multi-format resume screening

## Limitations & Future Work

**Current Limitations:**
- Text-only resumes
- Single job description at a time
- No duplicate candidate detection
- ~2-3 sec per resume (API dependent)

**Future Enhancements:**
- PDF/DOCX parsing
- Batch job screening
- Skill taxonomy
- Interview question generation
- Duplicate detection
- Team diversity scoring

## Cost
- 5 resumes: ~$0.02
- 50 resumes: ~$0.20
- 500 resumes: ~$2.00

## Testing
Run demo with 5 candidates:
```bash
python demo.py
```

Expected: Michael Chen (96), John Smith (85), Alex Rodriguez (62), Sarah Johnson (58), Dr. Martinez (45)

## Scoring Rubric (24-hour Challenge)
- Working agent: 30 pts
- Approach & model choice: 25 pts
- Code quality: 20 pts
- README clarity: 15 pts
- Tradeoff notes: 10 pts

## Key Decisions Documented
✓ Model choice: Claude 3.5 Sonnet (vs. specialized NLP)  
✓ Scoring approach: LLM reasoning (vs. embeddings)  
✓ Storage: JSON (vs. CSV/database)  
✓ Format: Text only (vs. PDF/DOCX)  

All decisions explained in README "Design Decisions" section.
