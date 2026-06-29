import pandas as pd

def clean_csv(input_file, output_file):
    # Load CSV
    df = pd.read_csv(input_file)

    # Example cleaning steps:
    # 1. Remove duplicate rows
    df = df.drop_duplicates()

    # 2. Handle missing values (fill with empty string or drop)
    df = df.fillna('')   # or use df.dropna()

    # 3. Strip extra spaces from string columns
    df = df.dropna(how='all')

    # Save cleaned CSV
    df.to_csv(output_file, index=False)
    print(f"Cleaned file saved as {output_file}")

# Example usage
if __name__ == "__main__":
    clean_csv("input.csv", "cleaned_output.csv")
