#!/usr/bin/env python3
import os, re, sys, json, zipfile

def scan_apk(apk_path, out_json):
    urls, bloks, classes = set(), set(), set()
    with zipfile.ZipFile(apk_path, "r") as z:
        for name in [n for n in z.namelist() if n.endswith(".dex")]:
            raw = z.read(name)
            for m in re.finditer(rb"https?://[A-Za-z0-9._/\-?=&%]+", raw):
                urls.add(m.group(0).decode("ascii", "ignore"))
            for m in re.finditer(rb"com\.bloks\.www\.[A-Za-z0-9_./\-]+", raw):
                bloks.add(m.group(0).decode("ascii", "ignore"))
            for m in re.finditer(rb"L(?:com/facebook|com/meta|com/crossapp)/[A-Za-z0-9_/]+(?:AccountsCenter|SSL|Trust|Tigon|Updater|FusedLocation|FBPay)[A-Za-z0-9_/$]*;", raw):
                classes.add(m.group(0).decode("ascii", "ignore"))
    report = {
        "apk": os.path.basename(apk_path),
        "urls": sorted(urls)[:200],
        "bloks_routes": sorted(bloks)[:150],
        "key_classes": sorted(classes)[:150],
    }
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"Scanned {apk_path}: {len(report['urls'])} URLs, {len(report['bloks_routes'])} Bloks, {len(report['key_classes'])} key classes.")

if __name__ == "__main__":
    scan_apk(sys.argv[1], sys.argv[2])
