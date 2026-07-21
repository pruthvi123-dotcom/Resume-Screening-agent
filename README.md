# Resume Screening Agent

AI-powered resume screening system that scores and ranks candidates against a job description using Claude AI.

## Features

- **Resume Parsing**: Extracts skills, experience, and education from text resumes
- **NLP Relevance Scoring**: Uses Claude to compare resumes against job requirements
- **Smart Ranking**: Automatically ranks candidates by fit (0-100 scale)
- **Detailed Reasoning**: Provides strengths, gaps, and hiring recommendations for each candidate
- **Batch Processing**: Screens 10+ resumes in a single run
- **Structured Output**: JSON results for easy integration with ATS systems

## Project Structure

```
.
├── data/
│   ├── resumes/              # Sample resumes (5 candidates)
│   │   ├── candidate_1.txt
│   │   ├── candidate_2.txt
│   │   ├── candidate_3.txt
│   │   ├── candidate_4.txt
│   │   └── candidate_5.txt
│   └── job_descriptions/     # Job posting
│       └── senior_backend_engineer.txt
├── src/
│   └── agent.py              # Main agent script
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── screening_results.json    # Output (generated after run)
```

## Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- Anthropic API key (get one free at https://console.anthropic.com)

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

**Required packages:**
- `anthropic==0.39.0` - Claude AI API client
- `python-docx==1.0.1` - DOCX file parsing (future enhancement)
- `PyPDF2==4.0.1` - PDF file parsing (future enhancement)

### 3. Configure API Key

Set your Anthropic API key as an environment variable:

**Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY = "your-api-key-here"
```

**Windows (Command Prompt):**
```cmd
set ANTHROPIC_API_KEY=your-api-key-here
```

**macOS/Linux:**
```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

Or create a `.env` file in the project root:
```
ANTHROPIC_API_KEY=your-api-key-here
```

### 4. Run the Agent

```bash
cd src
python agent.py
```

## How It Works

### Step 1: Job Description Loading
The agent reads the job description (`senior_backend_engineer.txt`) and extracts:
- Required skills
- Preferred qualifications
- Experience level expectations
- Technical domains

### Step 2: Resume Processing
For each resume, the agent:
1. Loads resume text from file
2. Sends to Claude with detailed scoring instructions
3. Claude analyzes resume against job requirements

### Step 3: Intelligent Scoring
Claude evaluates:
- **Required skills match** (core competencies)
- **Preferred skills match** (nice-to-have skills)
- **Experience level alignment** (years of experience)
- **Soft skills & leadership** (mentoring, communication)
- **Overall cultural fit**

Scoring breakdown:
- **90-100**: Exceptional fit - exceeds requirements
- **75-89**: Strong fit - meets all requirements
- **60-74**: Good fit - meets most requirements
- **45-59**: Moderate fit - core requirements only
- **30-44**: Weak fit - significant gaps
- **0-29**: Poor fit - major misalignment

### Step 4: Ranking & Output
Results are:
1. Ranked by relevance score (highest first)
2. Saved to `screening_results.json`
3. Displayed in console with CSV export

## Sample Output

```
================================================================================
RESUME SCREENING RESULTS - RANKED BY FIT
================================================================================

1. Michael Chen
   File: candidate_3.txt
   Score: 96/100 | Strong hire
   Summary: Excellent match with deep expertise in required areas
   Required Skills Met: 11/11
   Preferred Skills Met: 8/9
   Top Strengths: Microservices Architecture, Python Expert, Kubernetes Expert
   Key Gaps: Rust Experience Limited

2. John Smith
   File: candidate_1.txt
   Score: 85/100 | Consider
   Summary: Strong backend engineer with solid experience
   Required Skills Met: 10/11
   Preferred Skills Met: 6/9
   Top Strengths: Python, AWS, Kubernetes
   Key Gaps: Limited Kafka Experience

3. Alex Rodriguez
   File: candidate_4.txt
   Score: 62/100 | Consider
   Summary: Junior engineer with relevant tech stack but limited depth
   Required Skills Met: 7/11
   Preferred Skills Met: 2/9
   Top Strengths: Python, PostgreSQL, Docker
   Key Gaps: No Leadership Experience, Limited Scale

[... more candidates ...]

CSV SUMMARY:
Rank,Name,Score,Recommendation,File
1,Michael Chen,96,Strong hire,candidate_3.txt
2,John Smith,85,Consider,candidate_1.txt
3,Alex Rodriguez,62,Consider,candidate_4.txt
...
```

## Adding New Resumes

1. Add resume text file to `data/resumes/` folder
2. Name it descriptively (e.g., `candidate_jane_doe.txt`)
3. Run agent again - it will automatically screen the new resume

### Supported Resume Formats
- **.txt** - Plain text (currently supported)
- **.pdf** - PDF files (requires PyPDF2, add to agent.py)
- **.docx** - Word documents (requires python-docx, add to agent.py)

## Adding New Job Descriptions

1. Create new `.txt` file in `data/job_descriptions/`
2. Include sections for:
   - Role title and company
   - Key responsibilities
   - Required skills
   - Preferred qualifications
   - Nice-to-have skills
3. Update `agent.py` to use new job description:
   ```python
   job_description_path = "./data/job_descriptions/your_job_title.txt"
   ```
4. Run agent

## Design Decisions & Tradeoffs

### Model Choice: Claude 3.5 Sonnet
**Decision:** Used Claude 3.5 Sonnet for resume screening.

**Rationale:**
- Excellent text understanding and reasoning
- Good balance of cost and performance
- Handles detailed comparison tasks well
- Stable JSON output parsing

**Tradeoffs:**
- Faster models (Claude 3 Haiku) could reduce latency
- More expensive than specialized NLP models
- Requires API calls per resume (not local processing)

### Scoring Approach: LLM-based vs. Vector Similarity
**Decision:** Used Claude's reasoning for scoring (vs. pure embedding similarity).

**Rationale:**
- Claude understands nuanced differences (e.g., "8 years backend" vs. "2 years backend + 3 years research")
- Can weight skills contextually (e.g., Kafka is important if job emphasizes real-time)
- Provides business-friendly explanations ("why" scores matter)

**Tradeoffs:**
- Slower than pure vector similarity (more API calls)
- Could implement hybrid: vectors for initial ranking + Claude for top 5 deep review
- Pure embedding approach would be 10x faster

### Storage Format: JSON
**Decision:** Results saved as JSON (not CSV/database).

**Rationale:**
- Easy to parse in downstream systems
- Preserves structured data (arrays of strengths/gaps)
- Human-readable for quick review
- Can be imported to Excel/ATS tools

**Tradeoffs:**
- CSV would be simpler for spreadsheet import
- Database storage would enable ranking/filtering
- JSON files don't scale to 1000+ resumes (would switch to database)

### Resume Format: Text Only (Currently)
**Decision:** Currently supports text files only.

**Rationale:**
- Fastest to implement
- No external dependency issues
- Easy to test and debug

**Future Improvements:**
- Add PDF parsing (PyPDF2 in requirements.txt)
- Add DOCX parsing (python-docx in requirements.txt)
- Add OCR for image-based resumes

## Limitations & Future Work

### Current Limitations
1. **Text-only input** - Doesn't parse PDF/DOCX yet (code extensible)
2. **No duplicate detection** - Doesn't flag similar candidates
3. **Single job description** - Screens against one JD at a time (easy to parallelize)
4. **No filtering thresholds** - Returns all resumes, even very low scores
5. **API latency** - ~2-3 seconds per resume (dependent on API response)
6. **No rejection reasons** - Could better explain why candidates scored poorly

### Future Enhancements
1. Add PDF/DOCX parsing for real-world resumes
2. Bulk job screening (one resume against multiple JDs)
3. Skills taxonomy for consistent skill matching
4. Interview question generation for top candidates
5. Duplicate candidate detection
6. Continuous learning (track which high-scored candidates succeed)
7. Team diversity scoring
8. Skill gap recommendations ("hire this person + train them in X")

## Testing

The agent comes with 5 sample candidates:

1. **Candidate 1 (John Smith)** - Strong match, 8 years backend, missing some skills
2. **Candidate 2 (Sarah Johnson)** - Junior match, 5 years full-stack transitioning to backend
3. **Candidate 3 (Michael Chen)** - Exceptional match, 12 years, exceeds requirements
4. **Candidate 4 (Alex Rodriguez)** - Good match, 4 years backend, less experienced
5. **Candidate 5 (Dr. Elizabeth Martinez)** - Overqualified in ML, underqualified in production backend

Run the agent to see how it ranks these diverse candidates.

## Troubleshooting

### API Key Not Found
```
Error: ANTHROPIC_API_KEY environment variable not set
```
**Solution:** Set your API key in environment variables (see Setup section).

### No Resumes Found
```
No resume files found in ./data/resumes
```
**Solution:** Ensure resumes are in `data/resumes/` folder with `.txt` extension.

### JSON Parsing Error
```
Error parsing response: ...
```
**Solution:** Claude's response wasn't valid JSON. This is rare but can happen. Retry will usually succeed.

### Rate Limiting
If screening many resumes, you may hit API rate limits.
**Solution:** Add delays between API calls:
```python
import time
time.sleep(1)  # Wait 1 second between resumes
```

## Example Invocation

```bash
# Install dependencies
pip install -r requirements.txt

# Set API key
$env:ANTHROPIC_API_KEY = "sk-ant-..."

# Run agent
python src/agent.py

# View results
cat screening_results.json  # JSON output
```

## Cost Estimate

Running this agent on:
- **5 resumes**: ~$0.02 (Claude 3.5 Sonnet pricing)
- **50 resumes**: ~$0.20
- **500 resumes**: ~$2.00

Pricing scales linearly with number of resumes and job description length.

## Contributing

To add features:
1. Fork or clone the repo
2. Create a feature branch
3. Add your changes
4. Test with sample data
5. Submit PR with explanation

## License

MIT License - Feel free to use for personal or commercial projects.

## Support

For issues or questions:
1. Check Troubleshooting section above
2. Review Anthropic API documentation: https://docs.anthropic.com
3. Check sample results in `screening_results.json`

---

**Built with:** Python, Claude AI, Anthropic API  
**24-hour Challenge:** ✓ Complete
