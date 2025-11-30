#!/bin/bash

# Function to print the usage message
print_usage() {
    echo "Usage: $0 [--help] fasta_file"
    echo
    echo "Arguments:"
    echo "  fasta_file    Path to the FASTA file (used as both query and subject)"
    echo
    echo "Options:"
    echo "  --help        Display this help message and exit"
}

# Function to display a live progress bar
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
if [ "$#" -ne 1 ]; then
    print_usage
    exit 1
fi
# Files
base_path="../Pfam/Pfam_uniti_fasta_csv"
fasta_file="$base_path/$1"
output_file="water_output.txt"

# Clear the output file if it exists
> "$output_file"
echo "query,subject,identity" >> "$output_file"

# Extract the sequence identifiers
readarray -t seq_ids < <(grep "^>" "$fasta_file" | sed 's/>//; s/|.*//')

# Count the total number of alignments to be performed
total_alignments=$(((${#seq_ids[@]} * (${#seq_ids[@]} - 1)) / 2))
current_alignment=0

# Loop through each query sequence
for ((i = 0; i < ${#seq_ids[@]}; i++)); do
    qid="${seq_ids[i]}"

    # Extract the query sequence to a temporary file
    seqret -sequence "$fasta_file:$qid" -outseq temp_query.fa > /dev/null 2>&1

    # Loop through the remaining subject sequences (j > i evita duplicati)
    for ((j = i + 1; j < ${#seq_ids[@]}; j++)); do
        sid="${seq_ids[j]}"

        # Extract the subject sequence to a temporary file
        seqret -sequence "$fasta_file:$sid" -outseq temp_subject.fa > /dev/null 2>&1

        # Run needle, CONTROLLA SE IL COMANDO è WATER(local alignment) O NEEDLE(global alignment)
        water -asequence temp_query.fa -bsequence temp_subject.fa -gapopen 10.0 -gapextend 0.1 -datafile EPAM250 -outfile temp_needle_output > /dev/null 2>&1

        # Controlla se il file contiene una percentuale di identità
        if grep -q "# Identity:" temp_needle_output; then
            # Estrai la percentuale da "# Identity"
            identity=$(grep "# Identity:" temp_needle_output | awk -F'[()]' '{print $2}' | tr -d ' ')
        else
            identity="N/A"  # Se non c'è identità, metti "N/A" per segnalare il problema
        fi

        # Scrivi il risultato nel file di output
        echo "$qid,$sid,$identity" >> "$output_file"

        # Update progress
        ((current_alignment++))
        show_progress "$current_alignment" "$total_alignments"
    done
done

# Clean up temporary files
rm temp_query.fa temp_subject.fa temp_needle_output
