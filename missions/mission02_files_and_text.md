# Mission 02: Files & Text Processing

**Workspace:** `training_workspace/mission2`

Initialize this mission from the project root:

```bash
python3 trainer.py init 2
cd training_workspace/mission2
```

The trainer has created a few files for you:

- `system.log`
- `data1.txt`
- `data2.txt`

Your goal is to practice basic text processing commands.

---

## Objectives

- Read the beginning and end of files
- Filter lines with `grep`
- Count lines with `wc`
- Combine files
- Sort and deduplicate lines

---

## Tasks

1. Show the first 5 lines of `system.log`.
   - Hint: use a command that prints the "head" of a file.

2. Show the last 3 lines of `system.log`.

3. Display only the lines that contain the word `ERROR` (case-sensitive)
   from `system.log`.

4. Create a new file named `errors.log` that contains **only**
   the lines with `ERROR` from `system.log`.
   - Hint: use `grep` with output redirection (`>`).

5. Display how many lines are in `system.log`.
   - Hint: `wc -l system.log`.

6. Concatenate `data1.txt` and `data2.txt` into a new file
   named `all_data.txt`. The content of `all_data.txt` should be:
   - first the content of `data1.txt`
   - then the content of `data2.txt`.

7. Count how many lines are in `all_data.txt` and write **only that number**
   (no extra text, no spaces) into a new file named `line_count.txt`.

8. Use a command to sort the lines of `all_data.txt` alphabetically
   and display the result on the screen (no need to save to a file).

9. Use a command to show the unique lines in `all_data.txt`
   (you can assume there might be duplicates).
   - Hint: `sort` + `uniq`.

10. When you are done, go back to the project root and run the checker:

    ```bash
    cd /path/to/linux-cli-training
    python3 trainer.py check 2
    ```

    The checker will verify:

    - `errors.log` exists and all lines contain `ERROR`
    - `all_data.txt` exists and is not empty
    - `line_count.txt` exists and contains a positive integer

---

## Suggested Commands

- `head`
- `tail`
- `grep`
- `wc -l`
- `cat`
- `sort`
- `uniq`
- output redirection `>` and `>>`
