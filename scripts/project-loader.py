#!/usr/bin/env python3
"""
SEIZ Project Loader
Loads project context from seiz-brain PORTFOLIO.md + project BRAIN.md
Usage: python scripts/project-loader.py <project-id> [--brief] [--progress] [--assets]
"""
import argparse
import json
import re
import sys
from pathlib import Path

# Get paths from env or default
import os
SEIZ_KNOWLEDGE_PATH = os.environ.get("SEIZ_KNOWLEDGE_PATH", "/Users/tanustark/Works/seiz-brain/knowledge")
SEIZ_BRAIN_PATH = Path(SEIZ_KNOWLEDGE_PATH).parent

def parse_portfolio(portfolio_path):
    """Parse PORTFOLIO.md table into project list."""
    content = Path(portfolio_path).read_text()
    # Find table rows
    projects = []
    in_table = False
    for line in content.split('\n'):
        if line.strip().startswith('| ID') and 'Project' in line:
            in_table = True
            continue
        if in_table and line.strip().startswith('|'):
            parts = [p.strip() for p in line.split('|')]
            if len(parts) >= 7 and parts[1] and parts[1] != 'ID':
                pid = parts[1]
                project_link = parts[2]
                match = re.search(r'\[([^\]]+)\]\(([^)]+)\)', project_link)
                if match:
                    name = match.group(1)
                    path = match.group(2)
                else:
                    name = project_link
                    path = project_link
                projects.append({
                    "id": pid,
                    "name": name,
                    "type": parts[3],
                    "status": parts[4],
                    "phase": parts[5],
                    "next_action": parts[6],
                    "updated": parts[7] if len(parts) > 7 else "",
                    "path": path
                })
        elif in_table and not line.strip().startswith('|'):
            break
    return projects

def read_project_file(project_path, filename):
    """Read a project file if exists."""
    filepath = SEIZ_BRAIN_PATH / project_path / filename
    if filepath.exists():
        return filepath.read_text()
    return None

def load_project_context(project_id, include_brief=False, include_progress=False, include_assets=False, include_brain=True):
    """Load full project context."""
    portfolio_path = SEIZ_BRAIN_PATH / "PORTFOLIO.md"
    projects = parse_portfolio(portfolio_path)
    
    project = next((p for p in projects if p["id"] == project_id), None)
    if not project:
        return {"error": f"Project {project_id} not found in PORTFOLIO.md"}
    
    context = {
        "portfolio_entry": project,
        "project_path": project["path"]
    }
    
    if include_brain:
        brain_content = read_project_file(project["path"], "BRAIN.md")
        if brain_content:
            context["brain"] = brain_content
    
    if include_brief:
        brief_content = read_project_file(project["path"], "PROJECT_BRIEF.md")
        if brief_content:
            context["brief"] = brief_content
    
    if include_progress:
        progress_content = read_project_file(project["path"], "PROGRESS.md")
        if progress_content:
            context["progress"] = progress_content
    
    if include_assets:
        assets_content = read_project_file(project["path"], "ASSETS.md")
        if assets_content:
            context["assets"] = assets_content
    
    # Also check subdirectories for phase-specific files
    project_dir = SEIZ_BRAIN_PATH / project["path"]
    if project_dir.exists():
        subdirs = [d for d in project_dir.iterdir() if d.is_dir() and not d.name.startswith('.')]
        context["phases"] = []
        for subdir in subdirs:
            phase = {"name": subdir.name, "path": str(subdir.relative_to(SEIZ_BRAIN_PATH))}
            for fname in ["PROJECT_BRIEF.md", "PROGRESS.md", "PRD.md", "UI_DESIGN_BRIEF.md", "LEARNINGS.md"]:
                content = read_project_file(phase["path"], fname)
                if content:
                    phase[fname.lower().replace('.md', '')] = content
            context["phases"].append(phase)
    
    return context

def main():
    parser = argparse.ArgumentParser(description="SEIZ Project Loader")
    parser.add_argument("project_id", help="Project ID from PORTFOLIO.md (e.g., 01, 02)")
    parser.add_argument("--brief", action="store_true", help="Include PROJECT_BRIEF.md")
    parser.add_argument("--progress", action="store_true", help="Include PROGRESS.md")
    parser.add_argument("--assets", action="store_true", help="Include ASSETS.md")
    parser.add_argument("--brain", action="store_true", help="Include BRAIN.md (default: true)")
    parser.add_argument("--all", action="store_true", help="Include all files")
    parser.add_argument("--output", "-o", help="Output JSON file")
    parser.add_argument("--format", choices=["json", "markdown"], default="json", help="Output format")
    args = parser.parse_args()
    
    include_brain = args.brain or args.all or not (args.brief or args.progress or args.assets)
    
    context = load_project_context(
        args.project_id,
        include_brief=args.brief or args.all,
        include_progress=args.progress or args.all,
        include_assets=args.assets or args.all,
        include_brain=include_brain
    )
    
    if args.format == "json":
        output = json.dumps(context, indent=2)
    else:
        md = [f"# Project {args.project_id}: {context.get('portfolio_entry', {}).get('name', 'Unknown')}"]
        if "error" in context:
            md = [f"**Error**: {context['error']}"]
        else:
            p = context["portfolio_entry"]
            md.append(f"**Type**: {p['type']} | **Status**: {p['status']} | **Phase**: {p['phase']}")
            md.append(f"**Next Action**: {p['next_action']} | **Updated**: {p['updated']}")
            md.append(f"**Path**: `{p['path']}`\n")
            
            if "brain" in context:
                md.append("## BRAIN.md")
                md.append(context["brain"][:3000] + ("..." if len(context["brain"]) > 3000 else ""))
                md.append("")
            
            if "brief" in context:
                md.append("## PROJECT_BRIEF.md")
                md.append(context["brief"][:3000] + ("..." if len(context["brief"]) > 3000 else ""))
                md.append("")
            
            if "progress" in context:
                md.append("## PROGRESS.md")
                md.append(context["progress"][:3000] + ("..." if len(context["progress"]) > 3000 else ""))
                md.append("")
            
            if "assets" in context:
                md.append("## ASSETS.md")
                md.append(context["assets"][:3000] + ("..." if len(context["assets"]) > 3000 else ""))
                md.append("")
            
            if "phases" in context and context["phases"]:
                md.append("## Phases / Sub-projects")
                for phase in context["phases"]:
                    md.append(f"### {phase['name']} (`{phase['path']}`)")
                    for key, val in phase.items():
                        if key not in ["name", "path"]:
                            md.append(f"#### {key}")
                            md.append(val[:2000] + ("..." if len(val) > 2000 else ""))
                            md.append("")
        
        output = "\n".join(md)
    
    if args.output:
        Path(args.output).write_text(output)
        print(f"Written to {args.output}")
    else:
        print(output)

if __name__ == "__main__":
    main()