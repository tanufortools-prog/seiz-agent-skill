#!/usr/bin/env python3
"""
SEIZ Brand Audit Script
Scans brand assets (URLs, local files) and outputs structured analysis.
Usage: python scripts/brand-audit.py --input brief.md --output audit.md
"""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

# Optional deps - gracefully handle missing
try:
    import requests
    from bs4 import BeautifulSoup
    HAS_WEB = True
except ImportError:
    HAS_WEB = False

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False


def extract_colors_from_css(css_text):
    """Extract hex colors from CSS."""
    hex_pattern = r'#([0-9a-fA-F]{3,8})'
    return list(set(re.findall(hex_pattern, css_text)))


def extract_fonts_from_css(css_text):
    """Extract font-family declarations from CSS."""
    font_pattern = r'font-family\s*:\s*([^;]+)'
    return list(set(re.findall(font_pattern, css_text, re.IGNORECASE)))


def analyze_url(url):
    """Fetch and analyze a website for brand signals."""
    if not HAS_WEB:
        return {"error": "requests/beautifulsoup4 not installed"}
    
    try:
        resp = requests.get(url, timeout=10, headers={'User-Agent': 'SEIZ-BrandAudit/1.0'})
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, 'html.parser')
        
        # Extract inline styles and linked CSS
        colors = set()
        fonts = set()
        
        # Inline styles
        for tag in soup.find_all(style=True):
            colors.update(extract_colors_from_css(tag['style']))
            fonts.update(extract_fonts_from_css(tag['style']))
        
        # Linked CSS (fetch first few)
        for link in soup.find_all('link', rel='stylesheet')[:5]:
            href = link.get('href')
            if href:
                css_url = href if href.startswith('http') else f"{urlparse(url).scheme}://{urlparse(url).netloc}{href}"
                try:
                    css_resp = requests.get(css_url, timeout=5)
                    colors.update(extract_colors_from_css(css_resp.text))
                    fonts.update(extract_fonts_from_css(css_resp.text))
                except Exception:
                    pass
        
        # Meta signals
        meta = {}
        for tag in soup.find_all('meta'):
            if tag.get('property', '').startswith('og:'):
                meta[tag['property']] = tag.get('content', '')
            if tag.get('name') in ('description', 'keywords', 'theme-color'):
                meta[tag['name']] = tag.get('content', '')
        
        return {
            "url": url,
            "colors": sorted(colors),
            "fonts": sorted(fonts),
            "meta": meta,
            "title": soup.title.string if soup.title else None,
        }
    except Exception as e:
        return {"url": url, "error": str(e)}


def analyze_local_image(path):
    """Basic image analysis."""
    if not HAS_PIL:
        return {"error": "Pillow not installed"}
    
    try:
        img = Image.open(path)
        return {
            "path": str(path),
            "format": img.format,
            "mode": img.mode,
            "size": img.size,
            "aspect_ratio": round(img.width / img.height, 2),
        }
    except Exception as e:
        return {"path": str(path), "error": str(e)}


def parse_brief(brief_path):
    """Parse brief template for context."""
    content = Path(brief_path).read_text()
    # Simple extraction - could be more sophisticated
    return {"raw": content[:2000]}


def main():
    parser = argparse.ArgumentParser(description="SEIZ Brand Audit")
    parser.add_argument("--input", "-i", help="Brief file path")
    parser.add_argument("--urls", "-u", nargs="+", help="URLs to audit")
    parser.add_argument("--images", nargs="+", help="Local image paths")
    parser.add_argument("--output", "-o", help="Output markdown file")
    args = parser.parse_args()
    
    results = {
        "brief": parse_brief(args.input) if args.input else None,
        "urls": [analyze_url(u) for u in (args.urls or [])],
        "images": [analyze_local_image(Path(p)) for p in (args.images or [])],
    }
    
    # Generate markdown report
    md = ["# Brand Audit Report\n"]
    
    if results["brief"]:
        md.append("## Brief Context")
        md.append("```")
        md.append(results["brief"]["raw"])
        md.append("```\n")
    
    if results["urls"]:
        md.append("## Website Analysis")
        for r in results["urls"]:
            md.append(f"### {r.get('url', 'Unknown')}")
            if "error" in r:
                md.append(f"**Error**: {r['error']}")
            else:
                if r.get("title"):
                    md.append(f"**Title**: {r['title']}")
                if r.get("colors"):
                    md.append(f"**Colors found**: {', '.join(f'#{c}' for c in r['colors'][:20])}")
                if r.get("fonts"):
                    md.append(f"**Fonts declared**: {', '.join(r['fonts'][:10])}")
                if r.get("meta"):
                    md.append("**Meta signals**:")
                    for k, v in r["meta"].items():
                        md.append(f"  - {k}: {v}")
            md.append("")
    
    if results["images"]:
        md.append("## Local Asset Analysis")
        for r in results["images"]:
            md.append(f"### {r.get('path', 'Unknown')}")
            if "error" in r:
                md.append(f"**Error**: {r['error']}")
            else:
                md.append(f"- Format: {r.get('format')}")
                md.append(f"- Mode: {r.get('mode')}")
                md.append(f"- Dimensions: {r.get('size')[0]}×{r.get('size')[1]}")
                md.append(f"- Aspect ratio: {r.get('aspect_ratio')}:1")
            md.append("")
    
    output = "\n".join(md)
    
    if args.output:
        Path(args.output).write_text(output)
        print(f"Report written to {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()