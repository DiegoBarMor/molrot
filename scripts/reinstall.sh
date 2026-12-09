#!/bin/bash
set -eu

### Re-install the package locally

pip uninstall molrot -y || true
pip install .
rm -rf build molrot.egg-info
