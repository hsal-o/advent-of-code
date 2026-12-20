from utils.input import get_lines

def are_chunks_compatible(chunk, compatible_chunk):
    # Check for simple comparison to skip hard work
    if chunk == compatible_chunk:
        return True

    # Possible for chunk to be a substring of compatible_chunk.
    # Iterate through chunk and see if it matches compatible_chunk.
    for i in range(len(chunk)):
        # Accept wildcard
        if chunk[i] == "?" or compatible_chunk[i] == "?":
            continue

        if chunk[i] != compatible_chunk[i]:
            return False

    return True

def get_chunks(barcode, chunk_size):
    return [barcode[i:i+chunk_size] for i in range(chunk_size, len(barcode), chunk_size)]

def is_chunk_compatible(chunk, compatible_chunks):
    for compatible_chunk in compatible_chunks:
        if not are_chunks_compatible(chunk, compatible_chunk):
            return False
    return True

def is_valid_pattern(pattern, barcode):
    compatible_chunks = [pattern]

    chunks = get_chunks(barcode, len(pattern))
    for chunk in chunks:
        if is_chunk_compatible(chunk, compatible_chunks):
            compatible_chunks.append(chunk)
        else:
            return False
    return True

def get_min_instructions(barcode):
    for i in range(len(barcode)):
        pattern = barcode[0:i+1]

        if is_valid_pattern(pattern, barcode):
            return len(pattern)

def main():
    lines = get_lines("input.txt")

    barcode = "".join(lines)
    print(f"min instructions: {get_min_instructions(barcode)}")

if __name__ == "__main__":
    main()