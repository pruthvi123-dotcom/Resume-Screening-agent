"""
Resume Screening Agent using Claude AI.
Scores resumes against a job description and ranks candidates.
"""

import os
import json
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List

try:
    import anthropic
except ImportError:
    anthropic = None

SYSTEM_PROMPT = """You are an expert HR recruiter and resume screener with 15+ years of experience.
Your job is to evaluate resumes against a job description and rank candidates by fit.

For each resume, you will:
1. Extract key skills, experience, and education
2. Compare against job description requirements (required, preferred, nice-to-have)
3. Calculate a relevance score from 0-100
4. Provide concise reasoning for the score

Scoring guidelines:
- 90-100: Exceptional fit - exceeds most requirements, strong leadership/mentoring
- 75-89: Strong fit - meets all or nearly all required skills
- 60-74: Good fit - meets most required skills, some gaps in preferred areas
- 45-59: Moderate fit - meets core requirements but missing several key skills
- 30-44: Weak fit - missing multiple required skills or experience level mismatch
- 0-29: Poor fit - significant misalignment with requirements

Output your response as valid JSON with this structure:
{
  "candidate_name": "Full Name",
  "relevance_score": 85,
  "match_summary": "Brief summary of fit",
  "strengths": ["strength1", "strength2", "strength3"],
  "gaps": ["gap1", "gap2"],
  "required_met": "X/Y",
  "preferred_met": "X/Y",
  "recommendation": "Strong hire" | "Consider" | "Pass"
}

Be objective and consistent in your scoring. Focus on demonstrable skills and experience."""


def load_resume(filepath: str) -> str:
    """Load resume text from file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def load_job_description(filepath: str) -> str:
    """Load job description from file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def extract_candidate_name(resume_text: str, resume_filename: str) -> str:
    """Extract a candidate name from resume text or fallback to filename."""
    name_match = re.search(r"^([A-Z][a-z]+(?: [A-Z][a-z]+){0,2})$", resume_text, re.MULTILINE)
    if name_match:
        return name_match.group(1)
    return Path(resume_filename).stem.replace("_", " ").title()


def heuristic_score_resume(resume: str, job_description: str, resume_filename: str) -> Dict:
    """Score a resume using a local heuristic fallback."""
    resume_lower = resume.lower()
    job_lower = job_description.lower()

    # Build a set of high-value keywords from the job description.
    words = re.findall(r"\b[a-zA-Z0-9+\-.]{4,}\b", job_lower)
    stopwords = {
        "with", "that", "from", "this", "have", "your", "will", "their",
        "using", "about", "between", "should", "skills", "role", "team",
        "experience", "years", "strong", "remote", "work", "working",
        "environment", "development", "engineering", "software",
    }
    keywords = [w for w in words if w not in stopwords]
    counts = Counter(keywords)
    top_keywords = [word for word, _ in counts.most_common(20)]
    matched = [word for word in top_keywords if word in resume_lower]

    score = int(50 + 50 * len(matched) / max(1, len(top_keywords)))
    score = max(0, min(100, score))

    return {
        "candidate_name": extract_candidate_name(resume, resume_filename),
        "relevance_score": score,
        "match_summary": "Local heuristic match based on job keywords.",
        "strengths": matched[:5],
        "gaps": [word for word in top_keywords if word not in matched][:5],
        "required_met": f"{len(matched)}/{len(top_keywords)}",
        "preferred_met": "N/A",
        "recommendation": "Strong hire" if score >= 75 else "Consider" if score >= 60 else "Pass",
    }


def score_resume(resume: str, job_description: str, resume_filename: str) -> Dict:
    """Score a single resume against a job description using Anthropic or fallback."""
    use_remote = anthropic is not None and os.environ.get("ANTHROPIC_API_KEY")

    if use_remote:
        try:
            client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
            prompt = f"""Please analyze this resume against the job description and provide a relevance score.

JOB DESCRIPTION:
{job_description}

---

RESUME:
{resume}

---

Provide your analysis as valid JSON."""

            message = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=500,
                system=SYSTEM_PROMPT,
                messages=[{"role": "user", "content": prompt}],
            )

            response_text = message.content[0].text
            json_start = response_text.find("{")
            json_end = response_text.rfind("}") + 1
            json_str = response_text[json_start:json_end]
            score_data = json.loads(json_str)
            score_data["candidate_name"] = score_data.get("candidate_name") or extract_candidate_name(resume, resume_filename)
            return score_data
        except Exception as e:
            print(f"  Remote scoring failed, using local heuristic fallback: {e}")

    return heuristic_score_resume(resume, job_description, resume_filename)


def screen_resumes(
    resumes_dir: str, job_description_path: str, output_file: str = "results.json"
) -> List[Dict]:
    """Screen all resumes in a directory against job description."""
    # Load job description
    job_desc = load_job_description(job_description_path)

    # Get all resume files
    resumes_path = Path(resumes_dir)
    resume_files = sorted(resumes_path.glob("*.txt"))

    if not resume_files:
        print(f"No resume files found in {resumes_dir}")
        return []

    print(f"Found {len(resume_files)} resumes. Screening...\n")

    results = []

    # Score each resume
    for i, resume_file in enumerate(resume_files, 1):
        print(f"[{i}/{len(resume_files)}] Screening {resume_file.name}...")
        resume_text = load_resume(str(resume_file))

        try:
            score_data = score_resume(resume_text, job_desc, resume_file.name)
            score_data["resume_file"] = resume_file.name
            results.append(score_data)
            print(f"  Score: {score_data['relevance_score']}/100 - {score_data['recommendation']}")
        except json.JSONDecodeError as e:
            print(f"  Error parsing response: {e}")
        except Exception as e:
            print(f"  Scoring error: {e}")

    # Sort by relevance score (descending)
    results.sort(key=lambda x: x["relevance_score"], reverse=True)

    # Save results to JSON
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"\n✓ Results saved to {output_file}")
    return results


def print_results(results: List[Dict]) -> None:
    """Print ranked results to console."""
    if not results:
        print("No results to display.")
        return

    print("\n" + "=" * 80)
    print("RESUME SCREENING RESULTS - RANKED BY FIT")
    print("=" * 80 + "\n")

    for rank, candidate in enumerate(results, 1):
        print(f"{rank}. {candidate.get('candidate_name', 'Unknown')}")
        print(f"   File: {candidate.get('resume_file', 'N/A')}")
        print(f"   Score: {candidate['relevance_score']}/100 | {candidate['recommendation']}")
        print(f"   Summary: {candidate['match_summary']}")
        print(f"   Required Skills Met: {candidate.get('required_met', 'N/A')}")
        print(f"   Preferred Skills Met: {candidate.get('preferred_met', 'N/A')}")

        if candidate.get("strengths"):
            strengths = ", ".join(candidate["strengths"][:3])
            print(f"   Top Strengths: {strengths}")

        if candidate.get("gaps"):
            gaps = ", ".join(candidate["gaps"][:2])
            print(f"   Key Gaps: {gaps}")

        print()


def main():
    """Main entry point."""
    # File paths
    resumes_dir = "./data/resumes"
    job_description_path = "./data/job_descriptions/senior_backend_engineer.txt"
    output_file = "screening_results.json"

    # Check if required files exist
    if not os.path.exists(job_description_path):
        print(f"Error: Job description not found at {job_description_path}")
        return

    if not os.path.exists(resumes_dir):
        print(f"Error: Resumes directory not found at {resumes_dir}")
        return

    # Check API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY environment variable not set")
        return

    # Screen resumes
    results = screen_resumes(resumes_dir, job_description_path, output_file)

    # Print results
    print_results(results)

    # Print CSV summary for easy import
    print("\nCSV SUMMARY:")
    print("-" * 80)
    print("Rank,Name,Score,Recommendation,File")
    for rank, candidate in enumerate(results, 1):
        print(
            f"{rank},{candidate['candidate_name']},{candidate['relevance_score']},"
            f"{candidate['recommendation']},{candidate['resume_file']}"
        )


if __name__ == "__main__":
    main()
