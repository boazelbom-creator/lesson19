#!/usr/bin/env python3
"""
Repository Analysis Script
Analyzes Python repositories to calculate the percentage of code in small files (<150 lines)
"""

import pandas as pd
import subprocess
import os
import tempfile
import shutil
from pathlib import Path

def count_lines_in_file(file_path):
    """Count total lines in a file"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return len(f.readlines())
    except Exception as e:
        print(f"    Warning: Could not read {file_path}: {e}")
        return 0

def analyze_repository(repo_url, temp_dir):
    """
    Analyze a repository to calculate the percentage of lines in small Python files

    Args:
        repo_url: GitHub repository URL
        temp_dir: Temporary directory to clone the repo

    Returns:
        dict with analysis results
    """
    print(f"\n{'='*80}")
    print(f"Analyzing: {repo_url}")
    print(f"{'='*80}")

    result = {
        'total_py_files': 0,
        'small_py_files': 0,
        'total_lines': 0,
        'small_file_lines': 0,
        'score': 0.0,
        'status': 'SUCCESS',
        'error_message': ''
    }

    # Create a unique directory for this repo
    repo_name = repo_url.rstrip('/').split('/')[-1]
    clone_path = os.path.join(temp_dir, repo_name)

    try:
        # Clone the repository
        print(f"Cloning repository to {clone_path}...")
        clone_result = subprocess.run(
            ['git', 'clone', '--depth', '1', repo_url, clone_path],
            capture_output=True,
            text=True,
            timeout=300
        )

        if clone_result.returncode != 0:
            result['status'] = 'CLONE_ERROR'
            result['error_message'] = f"Failed to clone: {clone_result.stderr[:200]}"
            print(f"  ERROR: {result['error_message']}")
            return result

        print(f"  Successfully cloned!")

        # Find all Python files
        py_files = list(Path(clone_path).rglob('*.py'))
        result['total_py_files'] = len(py_files)

        print(f"  Found {len(py_files)} Python files")

        if len(py_files) == 0:
            result['score'] = 0.0
            result['status'] = 'NO_PY_FILES'
            print(f"  No Python files found - Score: 0.00%")
            return result

        # Analyze each Python file
        file_details = []
        for py_file in py_files:
            lines = count_lines_in_file(py_file)
            result['total_lines'] += lines

            if lines < 150:
                result['small_py_files'] += 1
                result['small_file_lines'] += lines

            file_details.append({
                'file': str(py_file.relative_to(clone_path)),
                'lines': lines,
                'is_small': lines < 150
            })

        # Calculate score
        if result['total_lines'] > 0:
            result['score'] = (result['small_file_lines'] / result['total_lines']) * 100
        else:
            result['score'] = 0.0

        # Print summary
        print(f"\n  Analysis Summary:")
        print(f"    Total Python files: {result['total_py_files']}")
        print(f"    Small files (<150 lines): {result['small_py_files']}")
        print(f"    Total lines in all files: {result['total_lines']:,}")
        print(f"    Lines in small files: {result['small_file_lines']:,}")
        print(f"    Score: {result['score']:.2f}%")

        # Print details of first few files
        print(f"\n  Sample files (first 10):")
        for detail in file_details[:10]:
            status = "SMALL" if detail['is_small'] else "LARGE"
            print(f"    [{status}] {detail['file']}: {detail['lines']} lines")

        if len(file_details) > 10:
            print(f"    ... and {len(file_details) - 10} more files")

    except subprocess.TimeoutExpired:
        result['status'] = 'TIMEOUT'
        result['error_message'] = 'Repository clone exceeded 5 minute timeout'
        print(f"  ERROR: {result['error_message']}")
    except Exception as e:
        result['status'] = 'ERROR'
        result['error_message'] = str(e)[:200]
        print(f"  ERROR: {result['error_message']}")
    finally:
        # Clean up cloned repository
        if os.path.exists(clone_path):
            try:
                shutil.rmtree(clone_path)
                print(f"  Cleaned up clone directory")
            except Exception as e:
                print(f"  Warning: Could not clean up {clone_path}: {e}")

    return result

def main():
    """Main function to process all repositories"""
    input_file = '/mnt/c/courseAI/lesson19/stage1.xlsx'
    output_file = '/mnt/c/courseAI/lesson19/stage2.xlsx'

    print(f"Reading input file: {input_file}")
    df = pd.read_excel(input_file)

    print(f"\nFound {len(df)} repositories to analyze")
    print(f"Columns: {df.columns.tolist()}")

    # Create temporary directory for cloning
    with tempfile.TemporaryDirectory() as temp_dir:
        print(f"\nUsing temporary directory: {temp_dir}")

        # Analyze each repository
        scores = []
        statuses = []

        for idx, row in df.iterrows():
            repo_url = row['קישור']

            if pd.isna(repo_url) or not repo_url:
                print(f"\nRow {idx+1}: No repository URL found")
                scores.append('N/A')
                statuses.append('NO_URL')
                continue

            result = analyze_repository(repo_url, temp_dir)

            # Store the score
            if result['status'] == 'SUCCESS' or result['status'] == 'NO_PY_FILES':
                scores.append(round(result['score'], 2))
            else:
                scores.append(f"ERROR: {result['status']}")

            statuses.append(result['status'])

    # Add score column to dataframe
    df['Score'] = scores

    # Save to stage2.xlsx
    print(f"\n{'='*80}")
    print(f"Saving results to: {output_file}")
    print(f"{'='*80}")

    df.to_excel(output_file, index=False)

    # Print final summary
    print(f"\nFinal Summary:")
    print(f"{'='*80}")
    print(f"Total repositories processed: {len(df)}")
    print(f"Successful analyses: {statuses.count('SUCCESS')}")
    print(f"Repositories with no Python files: {statuses.count('NO_PY_FILES')}")
    print(f"Errors encountered: {len([s for s in statuses if 'ERROR' in s or s == 'TIMEOUT'])}")
    print(f"\nOutput saved to: {output_file}")
    print(f"{'='*80}")

    # Display final dataframe
    print(f"\nFinal Results:")
    print(df.to_string())

if __name__ == '__main__':
    main()
