#!/usr/bin/env python3
"""
Translate EU5 event snippets to markdown documentation using OpenAI API.

This script reads event snippets from temp/COUNTRY/event_id.txt files,
translates them into readable markdown documentation using OpenAI's API,
and saves the results to src/ directory for mdBook compilation.
"""

import argparse
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
from tqdm import tqdm


def sort_key_event_id(event_id: str) -> tuple:
    """
    Extract numeric part from event_id for proper sorting.

    Event IDs have format: namespace.number (e.g., flavor_ara.1, flavor_ara.10)
    This function returns a tuple (namespace, number) for natural sorting.

    Args:
        event_id: Event ID string

    Returns:
        tuple: (namespace, number) where number is an integer
    """
    parts = event_id.rsplit('.', 1)
    if len(parts) == 2:
        namespace, number = parts
        try:
            return (namespace, int(number))
        except ValueError:
            # Fallback to string sorting if number parsing fails
            return (namespace, number)
    # Fallback to string sorting if no dot found
    return (event_id, 0)


def load_prompt_template(prompt_file: Path) -> str:
    """
    Load prompt template from file.

    Args:
        prompt_file: Path to prompt template file

    Returns:
        str: Prompt template with {event_code} placeholder

    Raises:
        FileNotFoundError: If prompt file doesn't exist
    """
    if not prompt_file.exists():
        raise FileNotFoundError(f"Prompt file not found: {prompt_file}")

    with open(prompt_file, "r", encoding="utf-8") as f:
        return f.read()


def load_event_snippet(filepath: Path) -> str:
    """Load event snippet from file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def translate_event_to_markdown(
    event_source_file: str,
    event_code: str,
    client: OpenAI,
    model_name: str,
    prompt_template: str,
) -> str:
    """
    Translate event code to markdown using OpenAI API.

    Args:
        event_code: The EU5 event code
        client: OpenAI client instance
        model_name: Model name to use for API call
        prompt_template: Prompt template with {event_code} placeholder

    Returns:
        str: Markdown documentation in Chinese
    """
    prompt = prompt_template.format(
        event_source_file=event_source_file, event_code=event_code
    )

    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant that translates game code into readable documentation.",
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
            max_tokens=2000,
        )

        markdown_content = response.choices[0].message.content
        if markdown_content is None:
            return f"# Translation Error\n\nAPI returned empty response for event:\n```\n{event_code}\n```"

        return markdown_content

    except Exception as e:
        tqdm.write(f"Error during API call: {e}")
        return f"# Translation Error\n\nFailed to translate event:\n```\n{event_code}\n```\n\nError: {str(e)}"


def generate_summary_md(events_by_country: dict, output_dir: Path):
    """
    Generate SUMMARY.md file for mdBook with all events organized by country.

    Args:
        events_by_country: Dict of {country_tag: [event_ids]}
        output_dir: Output directory (src/)
    """
    summary_path = output_dir / "SUMMARY.md"

    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("# Summary\n\n")
        f.write("# 动态历史事件\n\n")

        for country_tag in sorted(events_by_country.keys()):
            event_ids = sorted(events_by_country[country_tag], key=sort_key_event_id)

            # Create country chapter
            f.write(f"- [{country_tag}](./events/{country_tag}/index.md)\n")

            # List all events under this country
            for event_id in event_ids:
                # Create a readable title from event_id
                event_file = f"{event_id}.md"
                f.write(f"  - [{event_id}](./events/{country_tag}/{event_file})\n")

    tqdm.write(f"Generated {summary_path}")


def create_country_index(country_tag: str, event_ids: list, output_dir: Path):
    """
    Create an index.md file for each country with list of all events.

    Args:
        country_tag: Country tag (e.g., "ARA")
        event_ids: List of event IDs for this country
        output_dir: Base output directory
    """
    country_dir = output_dir / "events" / country_tag
    index_path = country_dir / "index.md"

    with open(index_path, "w", encoding="utf-8") as f:
        f.write(f"# {country_tag} 事件\n\n")
        f.write(f"本章节包含 {country_tag} 的所有动态历史事件。\n\n")

        for event_id in sorted(event_ids, key=sort_key_event_id):
            f.write(f"- [{event_id}](./{event_id}.md)\n")

    tqdm.write(f"  Created index: {index_path}")


def process_single_event(
    event_file: Path,
    output_file: Path,
    client: OpenAI,
    model_name: str,
    prompt_template: str,
    force: bool,
) -> tuple[str, bool, str]:
    """
    Process a single event file: translate and save.

    Args:
        event_file: Path to event snippet file
        output_file: Path to output markdown file
        client: OpenAI client instance
        model_name: Model name to use
        prompt_template: Prompt template
        force: Force re-translation even if file exists

    Returns:
        tuple: (event_id, was_translated, status_message)
    """
    event_id = event_file.stem

    # Check if file already exists (memory check)
    if output_file.exists() and not force:
        return (event_id, False, f"⏭️  Skipped: {event_id}")

    # Load event code
    event_code = load_event_snippet(event_file)

    # Translate to markdown
    markdown_content = translate_event_to_markdown(
        str(event_file), event_code, client, model_name, prompt_template
    )

    # Save markdown file
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(markdown_content)

    return (event_id, True, f"✅ Translated: {event_id}")


parser = argparse.ArgumentParser(
    description="Translate EU5 event snippets to markdown documentation"
)
parser.add_argument(
    "--prompt-file",
    type=Path,
    required=True,
    help="Path to prompt template file (must contain {event_code} placeholder)",
)
parser.add_argument(
    "--force",
    "-f",
    action="store_true",
    help="Force re-translation of events that already exist in output directory",
)
parser.add_argument(
    "--pattern",
    default="*",
    help="Glob pattern for country directories to process (e.g., 'ARA' or 'FRA*')",
)
parser.add_argument(
    "--temp-dir",
    type=Path,
    default=Path("temp"),
    help="Input directory containing extracted events (default: temp)",
)
parser.add_argument(
    "--output-dir",
    type=Path,
    default=Path("src"),
    help="Output directory for markdown files (default: src)",
)
parser.add_argument(
    "--workers",
    type=int,
    default=4,
    help="Number of concurrent workers for translation (default: 4)",
)


def main():
    """Main translation pipeline."""

    # Load environment variables from .env file
    load_dotenv()

    args = parser.parse_args()

    # Load prompt template (validate user input first)
    try:
        prompt_template = load_prompt_template(args.prompt_file)
        print(f"Using prompt from: {args.prompt_file}")
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return 1

    # Load configuration from environment variables
    api_key = os.getenv("OPENAI_API_KEY")
    api_base = os.getenv("OPENAI_API_BASE")
    model_name = os.getenv("OPENAI_MODEL_NAME")

    if not api_key:
        print("Error: OPENAI_API_KEY not found in environment variables or .env file")
        print("Please set OPENAI_API_KEY in your .env file or environment")
        return 1

    if not api_base:
        print("Error: OPENAI_API_BASE not found in environment variables or .env file")
        print("Please set OPENAI_API_BASE in your .env file or environment")
        return 1

    if not model_name:
        print(
            "Error: OPENAI_MODEL_NAME not found in environment variables or .env file"
        )
        print("Please set OPENAI_MODEL_NAME in your .env file or environment")
        return 1

    # Directories
    temp_dir = args.temp_dir
    output_dir = args.output_dir

    if not temp_dir.exists():
        print(f"Error: Input directory {temp_dir} does not exist")
        print("Please run extract_events.py first to generate event snippets")
        return 1

    # Ensure output directory exists
    (output_dir / "events").mkdir(parents=True, exist_ok=True)

    # Initialize OpenAI client
    print(f"Using API base: {api_base}")
    print(f"Using model: {model_name}")
    client = OpenAI(api_key=api_key, base_url=api_base)

    # Track events by country for SUMMARY.md generation
    events_by_country = {}

    # Process country directories matching pattern in temp/
    country_dirs = sorted([d for d in temp_dir.glob(args.pattern) if d.is_dir()])

    if not country_dirs:
        print(f"No country directories found matching pattern: {args.pattern}")
        return 1

    print(f"Found {len(country_dirs)} country directories to process")
    print(f"Force mode: {'ON' if args.force else 'OFF'}")
    print(f"Concurrent workers: {args.workers}\n")

    total_translated = 0
    total_skipped = 0

    # Outer progress bar for countries
    countries_pbar = tqdm(
        country_dirs,
        desc="Overall Progress",
        unit="country",
        position=0,
        leave=True
    )

    for country_dir in countries_pbar:
        country_tag = country_dir.name
        countries_pbar.set_description(f"Processing {country_tag}")

        # Create output directory for this country
        country_output_dir = output_dir / "events" / country_tag
        country_output_dir.mkdir(parents=True, exist_ok=True)

        # Get all event snippet files
        event_files = sorted(country_dir.glob("*.txt"), key=lambda p: sort_key_event_id(p.stem))
        event_ids = []
        translated = 0
        skipped = 0

        # Prepare tasks for concurrent execution
        tasks = []
        for event_file in event_files:
            event_id = event_file.stem
            event_ids.append(event_id)
            output_file = country_output_dir / f"{event_id}.md"
            tasks.append((event_file, output_file))

        # Inner progress bar for events
        events_pbar = tqdm(
            total=len(tasks),
            desc=f"  {country_tag} events",
            unit="event",
            position=1,
            leave=False
        )

        # Process events concurrently
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            # Submit all tasks
            future_to_event = {
                executor.submit(
                    process_single_event,
                    event_file,
                    output_file,
                    client,
                    model_name,
                    prompt_template,
                    args.force
                ): (event_file, output_file)
                for event_file, output_file in tasks
            }

            # Process results as they complete
            for future in as_completed(future_to_event):
                event_id, was_translated, status_msg = future.result()

                if was_translated:
                    translated += 1
                else:
                    skipped += 1

                events_pbar.set_postfix_str(status_msg)
                events_pbar.update(1)

        events_pbar.close()

        # Create country index
        create_country_index(country_tag, event_ids, output_dir)

        # Track for summary
        events_by_country[country_tag] = event_ids

        # Update SUMMARY.md incrementally after each country
        generate_summary_md(events_by_country, output_dir)

        total_translated += translated
        total_skipped += skipped

        # Update outer progress bar with cumulative stats
        countries_pbar.set_postfix(
            translated=total_translated,
            skipped=total_skipped
        )

    countries_pbar.close()

    print("\n" + "=" * 60)
    print("Translation complete!")
    print(f"  Total translated: {total_translated}")
    print(f"  Total skipped: {total_skipped}")
    print(f"  Output directory: {output_dir.absolute()}")
    print("=" * 60)
    print("\nNext steps:")
    print("  1. Run 'mdbook build' to generate the book")
    print("  2. Run 'mdbook serve' to preview locally")

    return 0


if __name__ == "__main__":
    exit(main())
