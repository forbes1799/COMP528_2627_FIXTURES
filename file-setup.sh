#!/bin/bash

# Directory containing extracted submissions
submission_dir="/users/forbes/private/Assignments/528/25-26/ass1/marking1/codegrade_slurm_runner/submissions/extracted"
curr_dir=$(pwd)


# Source file to copy
train_file="$curr_dir/$train_name"
test_file="$curr_dir/$test_name"
file_reader="$curr_dir/$file_reader_name"

#Edit files and array here to easily copy necessary files into students submission if not present
train_name="pop_128_128.dat"
file_reader="file_reader.c"

files=("$train_name" "$file_reader")

# Loop through all directories in 'top' level under the submission directory
find "$submission_dir"/*/top -type d | while read -r dir; do

    for file in "${files[@]}"; do
        # Copy the file if it does not exist in the destination
        if [ ! -f "$dir/$file" ]; then
            cp "$curr_dir/$file" "$dir"
            echo "Copied $file to $dir"
        else
            echo "$file already exists in $dir, skipping..."
        fi
    done
done