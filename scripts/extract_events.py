#!/usr/bin/env python3
"""
Extract EU5 Dynamic History Events from DHE files into individual snippets.

This script processes all flavor_*.txt files in events/DHE/ directory,
splits them into individual event definitions, and saves each event
as a separate file in temp/COUNTRY/event_id.txt format.
"""

import argparse
import re
from pathlib import Path
from typing import Optional


def extract_country_tag(filename: str) -> Optional[str]:
    """
    Extract country tag from filename.

    Examples:
        flavor_ARA.txt -> ARA
        flavor_ENG.txt -> ENG
        flavor_FRA_DAU.txt -> FRA_DAU
        flavor_tre.txt -> tre
        flavor_ven_papal_interdicts.txt -> ven_papal_interdicts
    """
    match = re.match(r"flavor_([A-Za-z_]+)\.txt", filename)
    if match:
        return match.group(1)
    return None


def extract_namespace(content: str) -> Optional[str]:
    """
    Extract namespace from file content.

    Example: 'namespace = flavor_ara' -> 'flavor_ara'
             'namespace = ireland' -> 'ireland'
    """
    match = re.search(r"^namespace\s*=\s*([a-z_]+)", content, re.MULTILINE)
    if match:
        return match.group(1)
    return None


def parse_event_file(filepath: Path) -> dict:
    """
    Parse an event file and extract individual events.

    Returns:
        dict: {event_id: event_content}
        Example: {"flavor_ara.1": "flavor_ara.1 = { ... }"}
    """
    with open(filepath, "r", encoding="utf-8-sig") as f:
        content = f.read()

    events = {}

    # Extract namespace from file
    namespace = extract_namespace(content)
    if not namespace:
        print(f"  Warning: Could not extract namespace from {filepath.name}")
        return events

    # Pattern to match event definitions: namespace.N = { ... }
    # We need to handle nested braces carefully
    pattern = rf"({re.escape(namespace)}\.\d+)\s*=\s*\{{"

    matches = list(re.finditer(pattern, content))

    for match in matches:
        event_id = match.group(1)
        start_pos = match.start()

        # Find the end of this event (matching closing brace)
        # Start counting braces from the opening brace of the event
        brace_start = match.end() - 1  # Position of the opening '{'
        brace_count = 1
        pos = brace_start + 1

        while pos < len(content) and brace_count > 0:
            if content[pos] == "{":
                brace_count += 1
            elif content[pos] == "}":
                brace_count -= 1
            pos += 1

        if brace_count == 0:
            event_content = content[start_pos:pos]
            events[event_id] = event_content

    return events


def save_event_snippets(events: dict, country_tag: str, output_dir: Path):
    """
    Save individual event snippets to temp/COUNTRY/event_id.txt

    Args:
        events: Dictionary of {event_id: event_content}
        country_tag: Country tag (e.g., "ARA", "ENG")
        output_dir: Base output directory (e.g., Path("temp"))
    """
    # Create country directory
    country_dir = output_dir / country_tag
    country_dir.mkdir(parents=True, exist_ok=True)

    # Save each event
    for event_id, event_content in events.items():
        event_file = country_dir / f"{event_id}.txt"
        with open(event_file, "w", encoding="utf-8") as f:
            f.write(event_content)
        print(f"  Saved: {event_file}")


parser = argparse.ArgumentParser(
    description="Extract EU5 events from DHE files into individual snippets"
)
parser.add_argument(
    "pattern",
    nargs="?",
    default="flavor_*.txt",
    help="Glob pattern for event files to process (default: flavor_*.txt)",
)
parser.add_argument(
    "--output-dir",
    default="temp",
    help="Output directory for extracted events (default: temp)",
)


def main():
    """Main extraction pipeline."""

    args = parser.parse_args()

    # Directories
    events_dir = Path("events/DHE")
    output_dir = Path(args.output_dir)

    # Ensure output directory exists
    output_dir.mkdir(parents=True, exist_ok=True)

    # Process files matching the pattern
    event_files = sorted(events_dir.glob(args.pattern))

    print(f"Found {len(event_files)} event files to process\n")

    total_events = 0

    for event_file in event_files:
        country_tag = extract_country_tag(event_file.name)

        if not country_tag:
            print(f"Warning: Could not extract country tag from {event_file.name}")
            continue

        print(f"Processing {event_file.name} (Tag: {country_tag})...")

        # Parse events from file
        events = parse_event_file(event_file)

        if events:
            # Save individual snippets
            save_event_snippets(events, country_tag, output_dir)
            print(f"  Extracted {len(events)} events\n")
            total_events += len(events)
        else:
            print("  No events found\n")

    print("Extraction complete!")
    print(f"Total events extracted: {total_events}")
    print(f"Output directory: {output_dir.absolute()}")


if __name__ == "__main__":
    main()
