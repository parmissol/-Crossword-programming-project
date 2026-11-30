import sys
import time

ACROSS, DOWN = 0, 1

def parse_structure(path):
    with open(path) as f:
        rows = [line.rstrip("\r\n") for line in f]
    rows = [r for r in rows if r.strip() != ""]
    width = max((len(r) for r in rows), default=0)
    return [[(ch if ch == "_" else "#") for ch in r.ljust(width, "#")] for r in rows]

def parse_words(path):
    with open(path) as f:
        words = [line.strip().upper() for line in f if line.strip()]
    words = sorted(set(words))
    return words

def find_slots(grid):
    h = len(grid)
    w = len(grid[0]) if h else 0
    slots = []
    for r in range(h):
        for c in range(w):
            if grid[r][c] != "_":
                continue
            if (c==0) or (grid[r][c-1] != "_"):
                cells = []
                current_c = c
                while current_c < w and grid[r][current_c] == "_":
                    cells.append((r,current_c))
                    current_c += 1
                if len(cells) >=2:
                    slots.append((r, c, ACROSS, cells))
            if (r==0) or (grid[r-1][c] != "_"):
                cells = []
                current_r = r
                while current_r < h and grid[current_r][c] == "_":
                    cells.append((current_r, c))
                    current_r += 1
                if len(cells) >=2:
                    slots.append((r, c, DOWN, cells))
    slots = sorted(slots)
    return [
        {"id": i, "row": r, "col": c, "dir": d, "length": len(cells), "cells": cells}
        for i, (r, c, d, cells) in enumerate(slots)
    ]

def find_crossings(slots):
    slots_through_cell = {}
    for slot in slots:
        for position_in_slot, cell in enumerate(slot["cells"]):
            if cell not in slots_through_cell:
                slots_through_cell[cell] = []
            slots_through_cell[cell].append((slot["id"], position_in_slot))

    crossings = {}
    for slot in slots:
        crossings[slot["id"]] = []

    for cell, slot_list in slots_through_cell.items():
        for first_slot_id, first_position in slot_list:
            for second_slot_id, second_position in slot_list:
                if first_slot_id != second_slot_id:
                    crossings[first_slot_id].append(
                        (first_position, second_slot_id, second_position)
                    )

    return crossings

def build_domains(slots, words):
    words_by_length = {}
    for word in sorted(words):
        word_length = len(word)
        if word_length not in words_by_length:
            words_by_length[word_length] = []
        words_by_length[word_length].append(word)

    domains = {}
    for slot in slots:
        matching_words = words_by_length.get(slot["length"], [])
        domains[slot["id"]] = list(matching_words)

    return domains

def is_consistent(slot, word, assignment, crossings, used):
    if len(word) != slot["length"]:
        return False

    if word in used:
        return False

    for my_position, other_slot_id, other_position in crossings[slot["id"]]:
        if other_slot_id not in assignment:
            continue
        other_word = assignment[other_slot_id]
        if word[my_position] != other_word[other_position]:
            return False

    return True

def backtrack(slots, domains, crossings, assignment, used, stats):
    if len(assignment) == len(slots):
        return True

    current_slot = None
    for slot in slots:
        if slot["id"] not in assignment:
            current_slot = slot
            break

    for word in domains[current_slot["id"]]:
        stats["candidates"] += 1

        if not is_consistent(current_slot, word, assignment, crossings, used):
            continue

        assignment[current_slot["id"]] = word
        used.add(word)

        if backtrack(slots, domains, crossings, assignment, used, stats):
            return True

        del assignment[current_slot["id"]]
        used.discard(word)

    return False


def print_grid(grid, slots, assignment):
    output_grid = [row[:] for row in grid]

    for slot in slots:
        word = assignment[slot["id"]]
        for (row, col), letter in zip(slot["cells"], word):
            output_grid[row][col] = letter

    for row in output_grid:
        print("".join(row))


def solve(structure_path, words_path):
    grid = parse_structure(structure_path)
    words = parse_words(words_path)
    slots = find_slots(grid)
    crossings = find_crossings(slots)
    domains = build_domains(slots, words)

    assignment = {}
    used = set()
    stats = {"candidates": 0}

    start_time = time.perf_counter()
    found_solution = backtrack(slots, domains, crossings, assignment, used, stats)
    elapsed_time = time.perf_counter() - start_time

    if found_solution:
        print_grid(grid, slots, assignment)
    else:
        print("No solution")

    print(f"Elapsed search time: {elapsed_time:.6f} seconds")
    print(f"Candidate assignments tried: {stats['candidates']}")
    return found_solution


def main():
    if len(sys.argv) != 3:
        print("Usage: python solver.py <structure_file> <words_file>")
        sys.exit(1)

    structure_path = sys.argv[1]
    words_path = sys.argv[2]
    solve(structure_path, words_path)


if __name__ == "__main__":
    main()