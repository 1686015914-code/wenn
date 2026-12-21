"""Fetch selected upstream skills into this project's .agents/skills. Python 3.9+, Git."""
import argparse
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

SOURCES = {
  "mono": [
    "yanliudesign/mono-color-skill",
    "c8ff70597ddedcd65f21a0b528f6a70c35690b0a",
    [
      "."
    ]
  ],
  "zine": [
    "gang-designer/gc-minimal-zine-poster-skill",
    "4cb0396ad4e834019f753b37e1c4f415f5e02026",
    [
      "."
    ]
  ],
  "design": [
    "ArnavPuri/designskills",
    "a2196abf00ec9a2ef149b745fb74025ddd64fc6e",
    [
      "skills/graphic-design",
      "skills/typography",
      "skills/layout-composition",
      "skills/color-palette",
      "skills/design-context",
      "skills/design-critique",
      "skills/social-media-graphic",
      "skills/image-generation"
    ]
  ],
  "canvas": [
    "anthropics/skills",
    "c82f95bc9d46711013adb11f692bcd915f559ce0",
    [
      "skills/canvas-design"
    ]
  ],
  "magazine": [
    "nexu-io/open-design",
    "7f5c0c0d96313388847a0a3aa66a87b7fb6b020d",
    []
  ],
  "xhs": [
    "JimLiu/baoyu-skills",
    "bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c",
    [
      "skills/baoyu-xhs-images"
    ]
  ],
  "ricoh": [
    "leonyibo/ricoh-gr-filter",
    "680fcbfc912c63ac879a156f118b358d6a049ed1",
    [
      "."
    ]
  ],
  "imagegen": [
    "openai/skills",
    "49f948faa9258a0c61caceaf225e179651397431",
    []
  ],
  "classic": [
    "Wyyyyuu/lightroom-style",
    "0dfe6649c439f28a4a9a037ee80016beb292f97c",
    []
  ],
  "portrait": [
    "dudachun/photo-cull-retouch",
    "59794649427c50bd98becbdaa300ae35f022b611",
    [
      "."
    ]
  ],
  "lightroom": [
    "eamonboyle/computer-use-photo-editing-skills",
    "d6405d6dbc32db8d005e2146ea3591cec9a19a83",
    [
      ".agents/skills/lr-computer-use",
      ".agents/skills/lr-composition",
      ".agents/skills/lr-lighting",
      ".agents/skills/lr-color-grade",
      ".agents/skills/lr-edit-session"
    ]
  ]
}
ROOT = Path(__file__).resolve().parent
NAMES = {"mono":"mono-color", "zine":"gc-minimal-zine-poster-v0-1",
         "ricoh":"ricoh-gr-filter", "portrait":"photo-cull-retouch"}

def git(repo,*args):
    subprocess.run(["git","-C",str(repo),*args],check=True)

def install(key):
    repo,rev,paths = SOURCES[key]
    if not paths:
        print(key,"— manual setup, see README.md")
        return
    dest = ROOT / ".agents" / "skills"
    todo = [(p, dest / (NAMES[key] if p=="." else Path(p).name)) for p in paths]
    todo = [(p,d) for p,d in todo if not d.exists() and not d.is_symlink()]
    if not todo:
        print(key,"— already present, skipped")
        return
    with TemporaryDirectory() as temp:
        git(temp,"init","-q")
        git(temp,"fetch","--depth=1","--filter=blob:none","https://github.com/"+repo+".git",rev)
        git(temp,"checkout",rev,"--",*[p for p,_ in todo])
        if "." not in paths:
            files=subprocess.check_output(["git","-C",temp,"ls-tree","--name-only",rev],text=True).splitlines()
            for f in ("LICENSE","LICENSE.txt","LICENSE.md","NOTICE"):
                if f in files:
                    git(temp,"checkout",rev,"--",f)
        for p,d in todo:
            src=Path(temp)/p
            if not (src/"SKILL.md").is_file() or src.is_symlink():
                raise ValueError("Missing skill entry: "+p)
            if any(f.is_symlink() for f in src.rglob("*")):
                raise ValueError("Review symlinks manually: "+p)
            dest.mkdir(parents=True,exist_ok=True)
            shutil.copytree(src,d,ignore=shutil.ignore_patterns(".git",".github","node_modules","__pycache__"))
            for license_file in Path(temp).glob("LICENSE*"):
                if license_file.is_file() and not (d/license_file.name).exists():
                    shutil.copy2(license_file,d)
            print("Added",d)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names",nargs="*",help="Choose entries or core (mono, zine, ricoh)")
    parser.add_argument("--apply",action="store_true",help="Download only the selected skills. No upstream scripts run.")
    args=parser.parse_args()
    keys=[]
    for name in args.names:
        if name=="core":
            keys.extend(["mono","zine","ricoh"])
        elif name in SOURCES:
            keys.append(name)
        else:
            parser.error("Unknown skill: "+name)
    if args.apply and not keys:
        parser.error("Choose at least one entry")
    for key in dict.fromkeys(keys or SOURCES):
        repo,rev,paths=SOURCES[key]
        print(key,repo,rev,paths or "manual")
        if args.apply:
            install(key)
