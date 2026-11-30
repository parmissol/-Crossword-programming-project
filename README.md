# Crossword Solver

**Course:** Artificial Intelligence

**Instructor:** Dr. Maryam Abdolali

**Submitted by:**
- Parmis Solgi
- Saba Gorji
- Saba Najafian

---

## About

Our solution to Problem 4. The program fills every horizontal and vertical slot of a crossword grid with words from a vocabulary, using recursive backtracking. Word lengths must match, letters must agree at crossings, and each word is used at most once. If nothing works, it prints `No solution`.

Python 3 with the standard library only. Nothing to install.

## Files

- `solver.py`: the solver
- `data/`: the five test cases (`structure0.txt` to `structure4.txt` and `words0.txt` to `words4.txt`). Cases 0 to 2 were provided; cases 3 and 4 (`structure3.txt`, `words3.txt`, `structure4.txt`, `words4.txt`) are input files we created ourselves.
- `report.pdf`, `written_answers.pdf`: report and written answers

Keep `solver.py` and the `data` folder next to each other.

## Run

```
python solver.py <structure_file> <words_file>
```

Example:

```
python solver.py data/structure0.txt data/words0.txt
```

On some machines the command is `python3`.

The output is the filled grid (`#` for blocked cells) or `No solution`, followed by the search time and the number of candidates tried.

## Test commands

```
python solver.py data/structure0.txt data/words0.txt
python solver.py data/structure1.txt data/words1.txt
python solver.py data/structure2.txt data/words2.txt
python solver.py data/structure3.txt data/words3.txt
python solver.py data/structure4.txt data/words4.txt
```

Or all five at once:

Linux / macOS:

```
for i in 0 1 2 3 4; do python solver.py data/structure$i.txt data/words$i.txt; done
```

Windows (PowerShell):

```
foreach ($i in 0..4) { python solver.py "data/structure$i.txt" "data/words$i.txt" }
```

## Input files we created

Test cases 3 and 4 are our own grids and vocabularies. They use the same format as the provided files, so they run the same way:

```
python solver.py data/structure3.txt data/words3.txt
python solver.py data/structure4.txt data/words4.txt
```

Test case 3 uses this grid and word list:

```
_____
_####
__###
_#___
```

```
blue, brown, red, green, black, white
```

The grid has a two-letter slot, and none of the words has two letters, so the solver correctly prints `No solution` (8 candidates tried).

The results for both cases are in `report.pdf` together with the other three.
