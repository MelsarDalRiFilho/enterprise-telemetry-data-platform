#!/usr/bin/env bash
# Backward-compatible entry point documented in README.md.
exec bash "$(dirname "$0")/preflight.sh"
