#!/bin/bash
set -euo pipefail

rm -f tests/data/uuu.rot.xtc
python3 molrot tests/data/uuu.pdb tests/data/uuu.rot
