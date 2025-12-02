# Linux CLI Training Missions

This repository is a small **hands-on training kit** for practicing basic Linux shell commands.

The idea is simple:

- You read the mission description in each `missions/missionXX_*.md` file.
- You use a real Linux shell (for example **WSL2 + Ubuntu**) to complete the tasks.
- You run `trainer.py` to **initialize** missions and **check** your progress (for missions 1–3).

It should feel a bit like a **coding test**, but for Linux commands.

---

## 1. Who is this for?

- Developers who mainly used Windows or GUI tools  
- People who want to be **comfortable** with Linux basics  
- Anyone who wants to practice:
  - navigation, files, directories  
  - text processing (`grep`, `wc`, `cat`, `tail`, `head`, `sort`, `uniq`)  
  - permissions (`chmod`, `chown`)  
  - processes & network commands  
  - basic Docker usage

No deep kernel or system-admin knowledge is required.

---

## 2. Requirements

- Python **3.8+**
- A Linux shell environment:
  - Native Linux **or**
  - **Windows + WSL2 + Ubuntu** (recommended)

### 2.1. If you are on Windows

1. Open **PowerShell** as Administrator.
2. Install WSL:

   ```powershell
   wsl --install -d Ubuntu
---

## 3. Getting the project ready

1. Copy / download this repository into your Linux environment.
   For example, if you downloaded a zip file:

   ```bash
   cd ~
   unzip linux-cli-training.zip
   cd linux-cli-training
   ```

   Or if you cloned from Git:

   ```bash
   cd ~
   git clone <your-repo-url> linux-cli-training
   cd linux-cli-training
   ```

2. Check that Python is available:

   ```bash
   python3 --version
   ```

   You should see something like `Python 3.10.x`.

The important files are:

```text
linux-cli-training/
├─ README.md
├─ trainer.py
└─ missions/
   ├─ mission01_basic_navigation.md
   ├─ mission02_files_and_text.md
   ├─ mission03_search_and_permissions.md
   ├─ mission04_processes_and_network.md
   └─ mission05_docker_and_logs.md
```

Mission workspaces will be created later under:

```text
training_workspace/
```

by `trainer.py`.

---

## 4. How missions work (step-by-step)

Each mission has two steps:

1. **Initialize** the mission (create workspace and starter files).
2. **Complete** the tasks described in the mission `.md` file.
3. (For missions 1–3) **Check** your work with `trainer.py`.

### 4.1. Initialize a mission

From the project root (`linux-cli-training`):

```bash
python3 trainer.py init 1
```

This will create:

```text
training_workspace/mission1
```

If the mission workspace already exists, it will be **reset** (deleted and recreated).

### 4.2. Move into the mission workspace

```bash
cd training_workspace/mission1
```

This is where you will type the Linux commands described in:

```text
missions/mission01_basic_navigation.md
```

Open that file with your favorite editor or with `cat`:

```bash
cd /path/to/linux-cli-training
cat missions/mission01_basic_navigation.md
```

or edit with `nano`:

```bash
nano missions/mission01_basic_navigation.md
```

### 4.3. Do the tasks

Follow the tasks in order. They describe what you should create, modify, or inspect.

Example for Mission 1:

- create directories `logs` and `archive`
- create files `readme.txt`, `logs/app.log`, `archive/app.log.bak`
- remove a temporary directory, etc.

You should practice by **typing the commands yourself**.
Try not to copy-paste everything.

### 4.4. Check your work

After you think you are done with the tasks for a mission that supports checks
(currently Missions 1–3), go back to the root:

```bash
cd /path/to/linux-cli-training
python3 trainer.py check 1
```

You will see output such as:

```text
[OK] Mission 1 checks passed! ✅
```

or error messages like:

```text
[FAIL] Mission 1 checks did not pass:
 - Missing file: mission1/logs/app.log
 - Directory 'mission1/temp' should have been removed
```

Use this feedback to fix your work and run `check` again.

---

## 5. Mission overview

### Mission 1 — Basic Navigation & Directories

- Practice:
  - `pwd`, `ls`, `cd`
  - `mkdir`, `rm -r`, `cp`, `mv`
  - creating simple text files
- Checker validates:
  - expected directories and files exist
  - content of `readme.txt`
  - a temporary directory has been removed

### Mission 2 — Files & Text Processing

- Practice:
  - `head`, `tail`, `grep`
  - `wc`, `sort`, `uniq`
  - output redirection (`>`, `>>`)
- Checker validates:
  - `errors.log` contains only lines with `"ERROR"`
  - `all_data.txt` was created
  - `line_count.txt` holds a positive integer

### Mission 3 — Search & Permissions

- Practice:
  - inspecting permissions with `ls -l`
  - `chmod` to set 600 / 700 / 755 / 644
  - running a simple shell script
  - `find` and `grep`
- Checker validates:
  - permissions for `secret.txt`, `script.sh`, `public/`, `public/info.txt`

### Mission 4 — Processes & Network (manual)

- Practice (no automatic checker):
  - `ps`, `top`, `grep` for processes
  - starting / killing a simple HTTP server
  - checking listening ports (`lsof`, `netstat`)
  - `ip addr`, `ping`
  - `tail -f` and `history`

### Mission 5 — Docker & Logs (manual)

- Practice (no automatic checker):
  - `docker images`, `docker ps`
  - `docker pull`, `docker run`, `docker logs`
  - `docker exec` to enter a container
  - bind-mounting a custom `index.html`
  - stopping and removing containers and images

---

## 6. Recommended learning path

1. **Mission 1** — until all checks pass
2. **Mission 2** — until all checks pass
3. **Mission 3** — until all checks pass
4. **Mission 4** — repeat the tasks a few times over several days
5. **Mission 5** — repeat until Docker commands feel natural

If at any point you feel lost, you can:

- re-run `init` to reset a mission workspace
- print the mission file again with `cat missions/...`
- use `history` to see your previous commands

---

## 7. Resetting a mission

If you want to start over:

```bash
cd /path/to/linux-cli-training
python3 trainer.py init 1
```

This will delete and recreate:

```text
training_workspace/mission1
```

All your previous work inside that mission will be lost, so use this carefully.

---

## 8. Tips

- Type commands manually to build muscle memory.
- Use `Tab` for auto-completion of paths and filenames.
- Use the arrow keys to navigate command history.
- Use `Ctrl + R` for reverse search in your history.
- Try to understand **why** each command works, not just which command.

---

## 9. Next steps

Once you are comfortable with these missions, you will have a solid base for:

- working on remote Linux servers (SSH)
- reading logs and debugging services
- running Docker containers in real projects
- understanding common DevOps / backend interview questions

Feel free to extend:

- add more missions
- add more checks in `trainer.py`
- create your own "company-style" challenges based on real tasks.
