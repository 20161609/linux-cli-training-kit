#!/usr/bin/env python3
import os
import sys
import shutil
import stat
from textwrap import dedent

BASE_DIR = os.path.join(os.getcwd(), "training_workspace")


def ensure_base():
    os.makedirs(BASE_DIR, exist_ok=True)


def reset_dir(path: str):
    if os.path.exists(path):
        shutil.rmtree(path)
    os.makedirs(path, exist_ok=True)


# -------------------------
# Mission 1: setup & check
# -------------------------
def setup_mission_1():
    ensure_base()
    mdir = os.path.join(BASE_DIR, "mission1")
    reset_dir(mdir)
    # We only create the base mission directory.
    # The tasks will create logs/, archive/, files, etc.
    print(f"[init] Mission 1 workspace created at: {mdir}")


def check_mission_1():
    mdir = os.path.join(BASE_DIR, "mission1")
    ok = True
    messages = []

    def expect_path(path, kind="file_or_dir"):
        nonlocal ok
        if not os.path.exists(path):
            ok = False
            messages.append(f"Missing {kind}: {os.path.relpath(path, BASE_DIR)}")

    # 1) directories logs/ and archive/
    logs_dir = os.path.join(mdir, "logs")
    archive_dir = os.path.join(mdir, "archive")
    expect_path(logs_dir, "directory")
    expect_path(archive_dir, "directory")

    # 2) readme.txt with first line "Linux mission 1"
    readme_path = os.path.join(mdir, "readme.txt")
    if not os.path.exists(readme_path):
        ok = False
        messages.append("Missing file: mission1/readme.txt")
    else:
        with open(readme_path, "r", encoding="utf-8", errors="ignore") as f:
            first_line = f.readline().rstrip("\n")
        if first_line != "Linux mission 1":
            ok = False
            messages.append(
                f"readme.txt first line is '{first_line}', expected 'Linux mission 1'"
            )

    # 3) logs/app.log exists and non-empty
    app_log = os.path.join(logs_dir, "app.log")
    if not os.path.exists(app_log):
        ok = False
        messages.append("Missing file: mission1/logs/app.log")
    else:
        if os.path.getsize(app_log) == 0:
            ok = False
            messages.append("File logs/app.log is empty")

    # 4) archive/app.log.bak exists
    app_log_bak = os.path.join(archive_dir, "app.log.bak")
    if not os.path.exists(app_log_bak):
        ok = False
        messages.append("Missing file: mission1/archive/app.log.bak")

    # 5) temp directory should not exist
    temp_dir = os.path.join(mdir, "temp")
    if os.path.exists(temp_dir):
        ok = False
        messages.append("Directory 'mission1/temp' should have been removed")

    if ok:
        print("[OK] Mission 1 checks passed! ✅")
    else:
        print("[FAIL] Mission 1 checks did not pass:")
        for m in messages:
            print(" -", m)
    return ok


# -------------------------
# Mission 2: setup & check
# -------------------------
def setup_mission_2():
    ensure_base()
    mdir = os.path.join(BASE_DIR, "mission2")
    reset_dir(mdir)

    system_log_content = dedent(
        """            2025-11-28 10:00:00 INFO  Application started
        2025-11-28 10:01:00 INFO  Listening on port 8000
        2025-11-28 10:02:00 ERROR Failed to connect to database
        2025-11-28 10:03:00 INFO  Retrying connection
        2025-11-28 10:04:00 ERROR Still cannot reach database
        2025-11-28 10:05:00 INFO  Shutting down
        """
    )

    data1 = dedent(
        """            apple
        banana
        cherry
        """
    )

    data2 = dedent(
        """            banana
        dragonfruit
        elderberry
        """
    )

    with open(os.path.join(mdir, "system.log"), "w", encoding="utf-8") as f:
        f.write(system_log_content)

    with open(os.path.join(mdir, "data1.txt"), "w", encoding="utf-8") as f:
        f.write(data1)

    with open(os.path.join(mdir, "data2.txt"), "w", encoding="utf-8") as f:
        f.write(data2)

    print(f"[init] Mission 2 workspace created at: {mdir}")


def check_mission_2():
    mdir = os.path.join(BASE_DIR, "mission2")
    ok = True
    messages = []

    errors_log = os.path.join(mdir, "errors.log")
    all_data = os.path.join(mdir, "all_data.txt")
    line_count = os.path.join(mdir, "line_count.txt")

    # 1) errors.log exists and all lines contain 'ERROR'
    if not os.path.exists(errors_log):
        ok = False
        messages.append("Missing file: mission2/errors.log")
    else:
        with open(errors_log, "r", encoding="utf-8", errors="ignore") as f:
            lines = [line.strip("\n") for line in f if line.strip()]
        if not lines:
            ok = False
            messages.append("errors.log is empty")
        for idx, line in enumerate(lines, 1):
            if "ERROR" not in line:
                ok = False
                messages.append(
                    f"errors.log line {idx} does not contain 'ERROR': {line}"
                )
                break

    # 2) all_data.txt exists
    if not os.path.exists(all_data):
        ok = False
        messages.append("Missing file: mission2/all_data.txt")
    else:
        size = os.path.getsize(all_data)
        if size == 0:
            ok = False
            messages.append("all_data.txt is empty")

    # 3) line_count.txt exists and contains an integer
    if not os.path.exists(line_count):
        ok = False
        messages.append("Missing file: mission2/line_count.txt")
    else:
        with open(line_count, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read().strip()
        if not content.isdigit():
            ok = False
            messages.append(
                f"line_count.txt should contain only a number, got: {content!r}"
            )
        else:
            if int(content) <= 0:
                ok = False
                messages.append("line_count.txt should contain a positive integer")

    if ok:
        print("[OK] Mission 2 checks passed! ✅")
    else:
        print("[FAIL] Mission 2 checks did not pass:")
        for m in messages:
            print(" -", m)

    return ok


# -------------------------
# Mission 3: setup & check
# -------------------------
def setup_mission_3():
    ensure_base()
    mdir = os.path.join(BASE_DIR, "mission3")
    reset_dir(mdir)

    secret_path = os.path.join(mdir, "secret.txt")
    script_path = os.path.join(mdir, "script.sh")
    public_dir = os.path.join(mdir, "public")

    with open(secret_path, "w", encoding="utf-8") as f:
        f.write("Top secret content.\n")

    with open(script_path, "w", encoding="utf-8") as f:
        f.write("#!/bin/bash\n")
        f.write('echo "Hello from script.sh"\n')

    os.makedirs(public_dir, exist_ok=True)

    # Give default permissions; user will change them
    os.chmod(secret_path, 0o644)
    os.chmod(script_path, 0o644)
    os.chmod(public_dir, 0o755)

    print(f"[init] Mission 3 workspace created at: {mdir}")


def _get_mode(path: str) -> int:
    """Return permission bits like 0o644."""
    st = os.stat(path)
    return stat.S_IMODE(st.st_mode)


def check_mission_3():
    mdir = os.path.join(BASE_DIR, "mission3")
    ok = True
    messages = []

    secret_path = os.path.join(mdir, "secret.txt")
    script_path = os.path.join(mdir, "script.sh")
    public_dir = os.path.join(mdir, "public")
    info_path = os.path.join(public_dir, "info.txt")

    # 1) secret.txt -> 600
    if not os.path.exists(secret_path):
        ok = False
        messages.append("Missing file: mission3/secret.txt")
    else:
        mode = _get_mode(secret_path)
        if mode != 0o600:
            ok = False
            messages.append(
                f"secret.txt permissions are {oct(mode)}, expected 0o600"
            )

    # 2) script.sh -> 700
    if not os.path.exists(script_path):
        ok = False
        messages.append("Missing file: mission3/script.sh")
    else:
        mode = _get_mode(script_path)
        if mode != 0o700:
            ok = False
            messages.append(
                f"script.sh permissions are {oct(mode)}, expected 0o700"
            )

    # 3) public/ -> 755
    if not os.path.exists(public_dir):
        ok = False
        messages.append("Missing directory: mission3/public/")
    else:
        mode = _get_mode(public_dir)
        if mode != 0o755:
            ok = False
            messages.append(
                f"public/ permissions are {oct(mode)}, expected 0o755"
            )

    # 4) public/info.txt exists and 644
    if not os.path.exists(info_path):
        ok = False
        messages.append("Missing file: mission3/public/info.txt")
    else:
        mode = _get_mode(info_path)
        if mode != 0o644:
            ok = False
            messages.append(
                f"public/info.txt permissions are {oct(mode)}, expected 0o644"
            )

    if ok:
        print("[OK] Mission 3 checks passed! ✅")
    else:
        print("[FAIL] Mission 3 checks did not pass:")
        for m in messages:
            print(" -", m)

    return ok


# -------------------------
# Mission 4 & 5: dummy setup
# -------------------------
def setup_mission_4():
    ensure_base()
    mdir = os.path.join(BASE_DIR, "mission4")
    reset_dir(mdir)
    print(f"[init] Mission 4 workspace created at: {mdir}")
    print("Note: Mission 4 is manual (no automatic checker).")


def check_mission_4():
    print("Mission 4 currently has no automatic checker.")
    print("Use it as manual practice for processes & networking.")
    return True


def setup_mission_5():
    ensure_base()
    mdir = os.path.join(BASE_DIR, "mission5")
    reset_dir(mdir)
    print(f"[init] Mission 5 workspace created at: {mdir}")
    print("Note: Mission 5 is manual (no automatic checker).")


def check_mission_5():
    print("Mission 5 currently has no automatic checker.")
    print("Use it as manual practice for Docker & logs.")
    return True


# -------------------------
# CLI entry
# -------------------------
def usage():
    print(
        dedent(
            """            Usage:
          python3 trainer.py init <mission_number>
          python3 trainer.py check <mission_number>

        Example:
          python3 trainer.py init 1
          python3 trainer.py check 1
        """
        )
    )


def main():
    if len(sys.argv) != 3:
        usage()
        sys.exit(1)

    cmd = sys.argv[1]
    mission = sys.argv[2]

    if mission not in {"1", "2", "3", "4", "5"}:
        print("Unknown mission number:", mission)
        usage()
        sys.exit(1)

    if cmd == "init":
        if mission == "1":
            setup_mission_1()
        elif mission == "2":
            setup_mission_2()
        elif mission == "3":
            setup_mission_3()
        elif mission == "4":
            setup_mission_4()
        elif mission == "5":
            setup_mission_5()
        else:
            usage()
    elif cmd == "check":
        if mission == "1":
            check_mission_1()
        elif mission == "2":
            check_mission_2()
        elif mission == "3":
            check_mission_3()
        elif mission == "4":
            check_mission_4()
        elif mission == "5":
            check_mission_5()
        else:
            usage()
    else:
        usage()
        sys.exit(1)


if __name__ == "__main__":
    main()
