# Mission 04: Processes & Network (Manual)

> This mission is **manual only**. There is no automatic checker yet.
> Treat it like real troubleshooting practice.

You can still initialize the workspace (for consistency), but it is not required:

```bash
python3 trainer.py init 4
cd training_workspace/mission4
```

You do not need any special files for this mission. You will be working
mostly with system-level commands.

---

## Objectives

- Inspect running processes
- Find specific processes with `grep`
- Start and stop a simple HTTP server
- Check listening ports
- Inspect IP addresses
- Use `ping`, `tail -f`, and `history`

---

## Tasks

1. Show all running processes on the system.
   - Hint: `ps aux` or `top`.

2. Find the processes that contain the word `python` in their command line.
   - Hint: `ps aux | grep python`.

3. Start a simple HTTP server on port 8000 in the background from `mission4`
   (for example, using Python):

   ```bash
   python3 -m http.server 8000 &
   ```

4. Verify that something is listening on port 8000.
   - Hint: `lsof -i :8000` or `netstat -tulpn`.

5. Kill the HTTP server process you started.
   - You can use `kill <PID>` or `pkill -f "http.server"`.

6. Show your current IP addresses.
   - Hint: `ip addr` or `ifconfig` (if installed).

7. Use `ping` to test connectivity to `google.com` (or another site),
   and stop it after a few lines using `Ctrl + C`.

8. Use `tail -f` on some log file (for example `/var/log/syslog`
   or another existing log), then stop with `Ctrl + C`.

9. Use `history` to display your recent commands.

10. Use `history` with a pipe and `grep` to show only the commands
    that include the word `python`.

There is no checker: you should simply make sure you understand
what each command is doing and why.

---

## Suggested Commands

- `ps aux`
- `top`
- `grep`
- `python3 -m http.server`
- `lsof`, `netstat`
- `kill`, `pkill`
- `ip addr`, `ifconfig`
- `ping`
- `tail -f`
- `history`
