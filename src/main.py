import argparse
import sys
from pathlib import Path
from phonetics import process_sentences_to_dict, save_as_csv, save_as_xlsx
from visualization import generate_3d_plots

def parse_arguments():
    parser = argparse.ArgumentParser(description="UA Phonetic Transcriber")
    parser.add_argument("-i", "--input", default="sentences.txt", help="Input text file")
    parser.add_argument("-o", "--output", default="output.csv", help="Output file (.csv or .xlsx)")
    parser.add_argument("-p", "--plot", action="store_true", help="Generate 3D surface plots for sentences")
    return parser.parse_args()

def load_sentences(file_path: str) -> list[str]:
    path = Path(file_path)
    if not path.exists():
        print(f"Error: {file_path} not found.")
        sys.exit(1)
    with open(path, 'r', encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip()]

def save_data(data_dict: dict, output_path: str):
    ext = Path(output_path).suffix.lower()
    if ext == '.xlsx':
        save_as_xlsx(data_dict, output_path)
    else:
        final_path = output_path if ext == '.csv' else f"{output_path}.csv"
        save_as_csv(data_dict, final_path)

def main():
    args = parse_arguments()
    sentences = load_sentences(args.input)

    if not sentences:
        print("Warning: Input file is empty.")
        return

    print(f"Processing {len(sentences)} items...")
    data_dict = process_sentences_to_dict(sentences)

    save_data(data_dict, args.output)

    if args.plot:
        # Generate plots in a folder named 'plots' in the current directory
        generate_3d_plots(data_dict, output_dir="plots")

    print(f"Success! Data saved to {args.output}")

if __name__ == "__main__":
    main()
