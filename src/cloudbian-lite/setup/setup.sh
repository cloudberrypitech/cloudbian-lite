#!/bin/bash

requirements_path="requirements.txt"
max_retries=10

# Function to draw a terminal progress bar
draw_progress() {
  local current=$1
  local total=$2
  local prefix=$3
  local width=40

  local percent=$((current * 100 / total))
  local filled=$((current * width / total))
  local empty=$((width - filled))

  printf "\r%-14s [" "$prefix"
  printf "%0.s#" $(seq 1 $filled)
  if [ "$empty" -gt 0 ]; then
    printf "%0.s-" $(seq 1 $empty)
  fi
  printf "] %3d%% (%d/%d)" "$percent" "$current" "$total"
}

# Read valid packages into an array (ignoring empty lines and comments)
packages=()
while IFS= read -r line || [ -n "$line" ]; do
  line=$(echo "$line" | tr -d '\r' | xargs)
  [[ -z "$line" || "$line" == \#* ]] && continue
  packages+=("$line")
done < "$requirements_path"

total_packages=${#packages[@]}
if [ "$total_packages" -eq 0 ]; then
  echo "No packages found in $requirements_path."
  exit 0
fi

# Phase 1: Check for missing packages with a progress bar
missing_packages=()
checked=0

for line in "${packages[@]}"; do
  # Strip version specifiers (==, >=, <=, ~=, !=) to get the base package name
  pkg_name=$(echo "$line" | sed -E 's/([=<>~!]=?).*//')

  if ! pip show "$pkg_name" >/dev/null 2>&1; then
    missing_packages+=("$line")
  fi

  ((checked++))
  draw_progress "$checked" "$total_packages" "Checking"
done
echo ""

total_missing=${#missing_packages[@]}
if [ "$total_missing" -eq 0 ]; then
  echo "All packages are already installed."
  exit 0
fi

# Phase 2: Install missing packages with a progress bar and retry logic
installed=0
draw_progress 0 "$total_missing" "Installing"

for pkg in "${missing_packages[@]}"; do
  retries=0
  while [ "$retries" -lt "$max_retries" ]; do
    # Run pip quietly so it does not break the progress bar
    if pip install "$pkg" >/dev/null 2>&1; then
      break
    else
      ((retries++))
      sleep 1
    fi
  done

  if [ "$retries" -eq "$max_retries" ]; then
    echo -e "\nError: Failed to install $pkg after $max_retries retries."
    exit 1
  fi

  ((installed++))
  draw_progress "$installed" "$total_missing" "Installing"
done
echo -e "\nDone!"
