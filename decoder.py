# Note: This code requires the 'python-docx' library.

import docx

def decode_secret_message(file_path, output_path="output.txt"):
    # Read the .docx file
    doc = docx.Document(file_path)
    
    # Dictionary to store grid positions
    grid = {}
    max_x = 0
    max_y = 0
    
    # Extract data from tables
    for table in doc.tables:
        # Skip the header row (row 0)
        for row in table.rows[1:]:
            cells = row.cells
            if len(cells) >= 3:
                try:
                    x_text = cells[0].text.strip()
                    char_text = cells[1].text.strip()
                    y_text = cells[2].text.strip()
                    
                    if x_text and char_text and y_text:
                        x = int(x_text)
                        character = char_text
                        y = int(y_text)
                        
                        grid[(x, y)] = character
                        max_x = max(max_x, x)
                        max_y = max(max_y, y)
                except (ValueError, IndexError) as e:
                    continue
    
    print(f"Grid size: {max_x + 1} x {max_y + 1}")
    print(f"Total characters in grid: {len(grid)}")
    
    # Build the grid output (y=0 at top, so iterate in reverse)
    output_lines = []
    for y in range(max_y, -1, -1):
        row = ""
        for x in range(max_x + 1):
            if (x, y) in grid:
                row += grid[(x, y)]
            else:
                row += " "
        output_lines.append(row)
    
    # Save to file
    with open(output_path, 'w', encoding='utf-8') as f:
        for line in output_lines:
            f.write(line + '\n')
    
    # Also print to console
    print("\nDecoded message:")
    for line in output_lines:
        print(line)
    
    print(f"\nOutput saved to: {output_path}")

# Example usage
if __name__ == "__main__":
    file_path = "example_table.docx"
    output_path = "decoded_message.txt"
    decode_secret_message(file_path, output_path)