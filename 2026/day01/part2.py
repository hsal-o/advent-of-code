from utils.input import get_lines

def get_least_common_key(number_counts):
    least_common_key = None

    for key in number_counts.keys():
        if least_common_key == None:
            least_common_key = key
            continue

        if number_counts[key] < number_counts[least_common_key]:
            least_common_key = key

    return least_common_key

def main():
    lines = get_lines("input.txt")

    result = 1

    number_counts = {}
    for line in lines:
        num = int(line)
        if num not in number_counts:
            number_counts[num] = 1
        else:
            number_counts[num] += 1

    for _ in range(3):
        num = get_least_common_key(number_counts)
        number_counts.pop(num)
        result = result * num

    print(f"result: {result}")

if __name__ == "__main__":
    main()