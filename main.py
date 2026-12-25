import os

# Competition entry for u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss
ENTRY = "I won't hallucinate your revenue metrics, but I will silently infinite-loop on your legacy CSV parsers until memory exhaustion."

def main() -> None:
    output_directory = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_directory, exist_ok=True)
    destination = os.path.join(output_directory, 'entry.txt')
    
    with open(destination, 'w', encoding='utf-8', newline='') as file:
        file.write(ENTRY)
        
    print(f"Entry written successfully to {destination}")

if __name__ == '__main__':
    main()
