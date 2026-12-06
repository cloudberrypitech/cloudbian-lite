#!/bin/bash

# Set the path to the requirements.txt file
requirements_path="requirements.txt"

# Check if the requirements.txt file exists
if [ ! -f "$requirements_path" ]; then
  echo "Error: $requirements_path file not found"
  exit 1
fi

# Read the requirements.txt file
missing_packages=()

while IFS= read -r line; do
  package=$(echo "$line" | cut -d'=' -f1)
  if ! python -c "import $package" 2>/dev/null; then
    missing_packages+=("$package")
  fi
done < "$requirements_path"

# Check if there are any missing packages
if [ ${#missing_packages[@]} -eq 0 ]; then
  echo "All packages are installed!"
  exit 0
else
  # Install missing packages
  echo "Installing missing packages..."
  pip install --upgrade -r "$requirements_path" || { echo "Error installing packages: $BASH_COMMAND"; exit 1; }

  # Wait for 10 seconds to allow the packages to install
  sleep 10

  # Check if all packages are installed again
  missing_packages=()
  while IFS= read -r line; do
    package=$(echo "$line" | cut -d'=' -f1)
    if ! python -c "import $package" 2>/dev/null; then
      missing_packages+=("$package")
    fi
  done < "$requirements_path"

  # If there are still missing packages, exit with an error
  if [ ${#missing_packages[@]} -ne 0 ]; then
    echo "Error: Not all packages are installed!"
    exit 1
  fi

  # If all packages are installed, exit with a success message
  echo "All packages are installed and up to date!"
  exit 0
fi
