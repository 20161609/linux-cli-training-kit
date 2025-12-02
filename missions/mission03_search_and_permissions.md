# Mission 03: Search & Permissions

**Workspace:** `training_workspace/mission3`

Initialize this mission from the project root:

```bash
python3 trainer.py init 3
cd training_workspace/mission3
```

The trainer has created:

- `secret.txt`
- `script.sh`
- directory `public/`

Your goal is to practice **permissions** and some basic search commands.

---

## Objectives

- Inspect permissions using `ls -l`
- Change permissions with `chmod` (600, 700, 755, 644)
- Make a script executable and run it
- Use `find` and `grep` for simple searches

---

## Tasks

1. Show the current permissions of `secret.txt`, `script.sh`, and `public/`.
   - Hint: `ls -l`.

2. Change the permissions of `secret.txt` so that:
   - only the owner can read and write it
   - no one else has any permission.
   - This should correspond to numeric mode `600`.

3. Change the permissions of `script.sh` so that:
   - only the owner can read, write, and execute it
   - no permissions for group or others.
   - This should correspond to numeric mode `700`.

4. Change the permissions of the `public/` directory so that:
   - everyone can read and execute it
   - only the owner can write to it.
   - This should correspond to numeric mode `755`.

5. Make sure `script.sh` is executable, then run it.
   - You should see its output in the terminal.

6. Create a new file inside `public/` named `info.txt`
   with any one-line content you like.

7. Ensure that `info.txt` has permissions `644`
   (owner read/write, group read, others read).

8. Use `find` to list all files under the current directory (`.`).

9. Use `grep` to search for the word `SECRET` in `secret.txt`.
   (It may or may not be there — the goal is to practice the command.)

10. When you are done, go back to the project root and run:

    ```bash
    cd /path/to/linux-cli-training
    python3 trainer.py check 3
    ```

    The checker will verify the permissions of:

    - `secret.txt`
    - `script.sh`
    - `public/`
    - `public/info.txt`

---

## Suggested Commands

- `ls -l`
- `chmod`
- `./script.sh`
- `find`
- `grep`
