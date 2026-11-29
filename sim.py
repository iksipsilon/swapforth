#!/usr/bin/env python3
"""Run the pure-Python SwapForth simulator (python/nuc.py) from any directory.

usage: sim.py [-c 2|4|8] [-b] [file.fs ...]
"""
import argparse
import os
import sys
import warnings

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(ROOT, d) for d in ("python", "shell")]

# Harmless Python 3.12 noise from the upstream sources
warnings.simplefilter("ignore", SyntaxWarning)
warnings.simplefilter("ignore", DeprecationWarning)

import nuc
import swapforth

parser = argparse.ArgumentParser(description="SwapForth Python simulator")
parser.add_argument("-c", type=int, choices=(2, 4, 8), default=4,
                    help="cell size in bytes (default: 4)")
parser.add_argument("-b", action="store_true",
                    help="big-endian (default: little-endian)")
parser.add_argument("files", nargs="*", help="Forth files to load at startup")
args = parser.parse_args()

t = nuc.Tethered(args.c, ">" if args.b else "<")
libs = [os.path.join(ROOT, d) for d in ("python", "anstests", "common")]
try:
    # Boot from the repo's own files first, so that a swapforth.fs in the
    # current directory cannot shadow them.
    t.searchpath = libs
    t.include("swapforth.fs")
    # include joins each entry to the name with "/", so "" allows absolute paths.
    t.searchpath = ["."] + libs + [""]
    for f in args.files:
        t.include(f)
except swapforth.Bye:
    pass
t.shell()
