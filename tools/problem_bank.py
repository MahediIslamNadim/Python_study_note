"""Parser and CLI practice companion for `520+easy_problem.md`.

Parses all sections (A-H) and numbered exercises from the Bengali/English
problem bank so learners can search by keyword, filter by topic, pick a daily
practice problem, or export the structured catalog to JSON.
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import random
import re
from typing import Dict, List, Optional, Sequence

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PROBLEM_FILE = REPO_ROOT / "520+easy_problem.md"

SECTION_RE = re.compile(r"^#\s+([A-Z])\.\s+(.+?)\s*$")
PROBLEM_RE = re.compile(r"^(\d+)\.\s+(.+?)\s*$")


@dataclass(frozen=True)
class Problem:
    """A single numbered practice problem from the problem bank."""

    number: int
    section_code: str
    section_title: str
    prompt: str


@dataclass(frozen=True)
class SectionSummary:
    """Summary metadata for a topic section (A-H)."""

    code: str
    title: str
    count: int
    first_number: int
    last_number: int


def load_problems(filepath: Path = DEFAULT_PROBLEM_FILE) -> List[Problem]:
    """Parse `520+easy_problem.md` into an ordered list of `Problem` objects."""
    if not filepath.is_file():
        raise FileNotFoundError(f"Problem bank file not found: {filepath}")

    problems: List[Problem] = []
    current_code = ""
    current_title = ""

    for raw_line in filepath.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue

        sec_match = SECTION_RE.match(line)
        if sec_match:
            current_code = sec_match.group(1)
            current_title = sec_match.group(2)
            continue

        prob_match = PROBLEM_RE.match(line)
        if prob_match:
            problems.append(
                Problem(
                    number=int(prob_match.group(1)),
                    section_code=current_code or "?",
                    section_title=current_title or "Uncategorized",
                    prompt=prob_match.group(2),
                )
            )

    return problems


def summarize_sections(problems: Sequence[Problem]) -> List[SectionSummary]:
    """Group problems by section code and return ordered section summaries."""
    buckets: Dict[str, List[Problem]] = {}
    for item in problems:
        buckets.setdefault(item.section_code, []).append(item)

    summaries: List[SectionSummary] = []
    for code, items in buckets.items():
        summaries.append(
            SectionSummary(
                code=code,
                title=items[0].section_title,
                count=len(items),
                first_number=items[0].number,
                last_number=items[-1].number,
            )
        )
    return summaries


def get_problem(problems: Sequence[Problem], number: int) -> Problem:
    """Return the problem matching `number`, or raise KeyError if not found."""
    for item in problems:
        if item.number == number:
            return item
    raise KeyError(f"Problem #{number} not found.")


def filter_by_section(
    problems: Sequence[Problem], section_code: str
) -> List[Problem]:
    """Return all problems belonging to `section_code` (case-insensitive)."""
    code = section_code.strip().upper()
    return [item for item in problems if item.section_code == code]


def search_problems(problems: Sequence[Problem], keyword: str) -> List[Problem]:
    """Case-insensitive substring search across problem prompts and section titles."""
    needle = keyword.strip().lower()
    if not needle:
        return []
    return [
        item
        for item in problems
        if needle in item.prompt.lower() or needle in item.section_title.lower()
    ]


def pick_random_problem(
    problems: Sequence[Problem],
    section_code: Optional[str] = None,
    seed: Optional[int] = None,
) -> Problem:
    """Pick a random problem (optionally scoped to a section and RNG seed)."""
    pool = filter_by_section(problems, section_code) if section_code else list(problems)
    if not pool:
        raise ValueError(
            f"No problems available for section '{section_code}'."
            if section_code
            else "Problem list is empty."
        )
    rng = random.Random(seed)
    return rng.choice(pool)


def export_catalog_json(problems: Sequence[Problem], output_path: Path) -> Path:
    """Write the parsed problem bank to a UTF-8 JSON file."""
    payload = {
        "total_problems": len(problems),
        "sections": [asdict(s) for s in summarize_sections(problems)],
        "problems": [asdict(p) for p in problems],
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return output_path


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="CLI practice companion for Python_study_note (520+easy_problem.md)."
    )
    parser.add_argument(
        "--file",
        type=Path,
        default=DEFAULT_PROBLEM_FILE,
        help="Path to the problem bank Markdown file.",
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Print total problem count and per-section breakdown.",
    )
    parser.add_argument(
        "--section",
        type=str,
        help="Filter by section code (A-H).",
    )
    parser.add_argument(
        "--search",
        type=str,
        help="Search problems by Bengali or English keyword.",
    )
    parser.add_argument(
        "--get",
        type=int,
        help="Display a specific problem by its number (1-520).",
    )
    parser.add_argument(
        "--random",
        action="store_true",
        help="Pick a random problem (optionally filtered by --section).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional RNG seed for reproducible --random selection.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=10,
        help="Maximum rows to display for --section or --search (default: 10).",
    )
    parser.add_argument(
        "--export-json",
        type=Path,
        help="Export the structured problem bank to a JSON file.",
    )
    args = parser.parse_args(argv)
    problems = load_problems(args.file)

    if args.export_json:
        out = export_catalog_json(problems, args.export_json)
        print(f"Exported {len(problems)} problems to {out}")
        return 0

    if args.stats:
        print(f"Total problems: {len(problems)}")
        for sec in summarize_sections(problems):
            print(
                f"  [{sec.code}] {sec.title} "
                f"({sec.count} problems: #{sec.first_number}-#{sec.last_number})"
            )
        return 0

    if args.get is not None:
        item = get_problem(problems, args.get)
        print(f"[{item.section_code}] #{item.number}: {item.prompt}")
        return 0

    if args.random:
        item = pick_random_problem(problems, section_code=args.section, seed=args.seed)
        print(f"[{item.section_code}] #{item.number}: {item.prompt}")
        return 0

    if args.search:
        matches = search_problems(problems, args.search)
        print(f"Found {len(matches)} matches for '{args.search}':")
        for item in matches[: args.limit]:
            print(f"  [{item.section_code}] #{item.number}: {item.prompt}")
        return 0

    if args.section:
        items = filter_by_section(problems, args.section)
        print(f"Section {args.section.upper()} ({len(items)} problems):")
        for item in items[: args.limit]:
            print(f"  #{item.number}: {item.prompt}")
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
