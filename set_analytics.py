#!/usr/bin/env python3
"""Put your Cloudflare Web Analytics token into every page: python3 set_analytics.py <token>"""
import pathlib, sys
tok = sys.argv[1]
for f in pathlib.Path(__file__).parent.glob("*.html"):
    s = f.read_text()
    if "CLOUDFLARE_TOKEN_HERE" in s:
        f.write_text(s.replace("CLOUDFLARE_TOKEN_HERE", tok)); print("set", f.name)
