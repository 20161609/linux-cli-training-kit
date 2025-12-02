# Mission 01: Basic Navigation & Directories

**Workspace:** `training_workspace/mission1`

Initialize this mission from the project root:

```bash
python3 trainer.py init 1
cd training_workspace/mission1
```

The trainer prepares an empty workspace. Your goal is to create and manipulate
directories and files using basic Linux commands.

---

## Objectives

- Practice `pwd`, `ls`, `cd`
- Create and remove directories
- Create and copy files
- Get comfortable with relative paths

---

## Tasks

1. Print the current working directory.
   - Use a command to show the full path of where you are.

2. List all files and directories in the current directory in **long** format,
   including hidden ones.
   - Hint: options for `ls` can help.

3. Create a new directory named `logs`.

4. Create a new directory named `archive`.

5. Create a file named `readme.txt` in `mission1` with the first line exactly:

   ```text
   Linux mission 1
   ```

   You can use `echo`, `nano`, `vim`, or any text editor.

6. Inside the `logs` directory, create a file named `app.log`
   with at least one line of text (any content).

7. Copy the file `logs/app.log` to `archive/app.log.bak`.
   - The copy in `archive` should have the name `app.log.bak`.

8. Create a temporary directory named `temp` inside `mission1`,
   then create an empty file `temp/junk.txt`.

9. Remove the entire `temp` directory (and its contents).
   - Be careful when using recursive remove commands.

10. When you are done, go back to the project root and run the checker:

    ```bash
    cd /path/to/linux-cli-training
    python3 trainer.py check 1
    ```

    If all checks pass, this mission is complete.

---

## Suggested Commands

- `pwd`
- `ls`, `ls -al`
- `cd`
- `mkdir`
- `rm -r`
- `cp`
- `echo`, `nano`, or `vim`
