#!/usr/bin/env python3
"""
Demo script - Run sample resume screening with explanation.
"""

import os
import sys

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from agent import screen_resumes, print_results


def demo():
    """Run demo with full explanation."""
    print("\n" + "=" * 80)
    print("RESUME SCREENING AGENT - DEMO")
    print("=" * 80)
    print("""
This agent screens resumes against a job description using AI reasoning.

DEMO SETUP:
- Job: Senior Backend Engineer (Remote)
- Company: TechCorp Solutions
- Resumes: 5 diverse candidates with varying backgrounds

HOW IT WORKS:
1. Load job description with requirements
2. For each resume:
   - Extract skills, experience, education
   - Compare against job requirements using AI
   - Score 0-100 based on fit
   - Provide reasoning and recommendations
3. Rank candidates by relevance score

EXPECTED RESULTS:
- Exceptional candidates (score 90+): Suitable for fast-track
- Strong candidates (score 75-89): Schedule interviews
- Good candidates (score 60-74): Consider if pipeline thin
- Weak/Poor (score <60): Continue searching

Let's screen the sample resumes...
""")
    print("=" * 80 + "\n")

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("⚠️ WARNING: ANTHROPIC_API_KEY not set. Using a local heuristic fallback for scoring.")
    else:
        print("✓ API Key configured")

    print("✓ Starting screening...\n")

    # Run screening
    results = screen_resumes(
        resumes_dir="./data/resumes",
        job_description_path="./data/job_descriptions/senior_backend_engineer.txt",
        output_file="screening_results.json",
    )

    # Print results
    if results:
        print_results(results)

        print("\n" + "=" * 80)
        print("INTERPRETATION GUIDE")
        print("=" * 80)
        print("""
SCORE RANGES:
  90-100  → STRONG HIRE - Schedule interview immediately
  75-89   → CONSIDER - Solid candidate, worth interviewing
  60-74   → MAYBE - Meet core requirements, some gaps
  45-59   → WEAK - Missing multiple key skills
  0-44    → PASS - Significant misalignment

RECOMMENDATION FIELD:
  - "Strong hire"     → Top tier candidate
  - "Consider"        → Good candidate for interview
  - "Pass"            → Not a good fit for this role

NEXT STEPS:
  1. Top scorers: Fast-track to interviews
  2. Review strengths/gaps for each candidate
  3. Use feedback to refine job description
  4. Contact candidates in rank order
""")
        print("=" * 80 + "\n")
        return True
    else:
        print("❌ No results generated")
        return False


if __name__ == "__main__":
    success = demo()
    sys.exit(0 if success else 1)
