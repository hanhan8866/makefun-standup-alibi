"""Entry program for make.fun: writes the one-line entry to /output/entry.txt.
Deterministic, stdlib only, no network, no clock, no files outside the repo.\n"""
import os

LINE = "I missed standup because my alarm, my coffee machine, and my laptop held a vote at 8:59 and unanimously decided I was 'blocked — awaiting human.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
