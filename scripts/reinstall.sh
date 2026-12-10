#!/bin/bash
set -eu

### Re-install the package locally

pip uninstall molrotate -y || true
pip install .
rm -rf build molrotate.egg-info
