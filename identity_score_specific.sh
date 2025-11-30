#!/bin/bash

# Function to print the usage message
print_usage() {
    echo "Usage: $0 [--help] query_id subject_id fasta_file"
    echo
    echo "Arguments:"
    echo "  query_id    ID of the query sequence"
    echo "  subject_id  ID of the subject sequence"
    echo "  fasta_file  Path to the FASTA file (used as both query and subject)"
    echo
    echo "Options:"
    echo "  --help      Display this help message and exit"
}

# Function to display a live progress bar (not needed here, but kept for structure)
show_progress() {
    local current=$1
    local total=$2
    local width=50
    local percent=$((current * 100 / total))

    # Calculate how many filled slots there should be
    local filled=$((width * current / total))

    # Create the bar string
    printf -v bar "%*s" "$filled"
    printf -v empty "%*s" "$((width - filled))"

    # Output the progress bar
    printf "\r[${bar// /#}${empty// /-}] %3d%% - Alignment %d of %d" "$percent" "$current" "$total"
}

# Check if the --help flag is present
if [ "$1" == "--help" ]; then
    print_usage
    exit 0
fi

# Check if the correct number of arguments is provided
if [ "$#" -ne 3 ]; then
    print_usage
    exit 1
fi

# Arguments
query_id="$1"
subject_id="$2"
fasta_file="../Pfam/Pfam_set/$3"
output_file="needle_output.txt"
temp_output_file="temp_needle_output.txt"
copied_temp_output_file="copied_temp_needle_output.txt"  # Changed filename for copy

# Clear the output file if it exists
> "$output_file"
echo "query,subject,identity" >> "$output_file"

# Check if the query_id and subject_id exist in the FASTA file
if ! grep -q "^>$query_id" "$fasta_file"; then
    echo "Error: query ID '$query_id' not found in the FASTA file."
    exit 1
fi

if ! grep -q "^>$subject_id" "$fasta_file"; then
    echo "Error: subject ID '$subject_id' not found in the FASTA file."
    exit 1
fi

# Extract the query sequence to a temporary file
seqret -sequence "$fasta_file:$query_id" -outseq temp_query.fa > /dev/null 2>&1

# Extract the subject sequence to a temporary file
seqret -sequence "$fasta_file:$subject_id" -outseq temp_subject.fa > /dev/null 2>&1

# Run needle
needle -asequence temp_query.fa -bsequence temp_subject.fa -gapopen 1.0 -gapextend 0.1 -datafile EPAM250 -outfile $temp_output_file > /dev/null 2>&1

# Check if the file contains a percentage of identity
if grep -q "# Identity:" $temp_output_file; then
    # Extract the identity percentage from "# Identity"
    identity=$(grep "# Identity:" $temp_output_file | awk -F'[()]' '{print $2}' | tr -d ' ')
else
    identity="N/A"  # If no identity is found, mark it as "N/A"
fi

# Write the result to the output file
echo "$query_id,$subject_id,$identity" >> "$output_file"

# Copy the temp_needle_output file to a new unique file to avoid overwrite
cp $temp_output_file ./$copied_temp_output_file

# Clean up temporary files
rm temp_query.fa temp_subject.fa $temp_output_file
