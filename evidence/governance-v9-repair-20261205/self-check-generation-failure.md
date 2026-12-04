# Self-check generation failure and recovery

- Original command: unquoted here-document used to write `MIKO-Manus-Governance-Repair-Self-Check.md`.
- Observed stderr: `bash: runner-final-local.stdout: command not found`; `bash: UNKNOWN_DEFINITION: command not found`; `bash: NOT_RUN: command not found`.
- Exit Code: command sequence continued because the shell block did not use `set -e`; the generated file was therefore treated as invalid and not accepted.
- Root cause: shell command substitution in Markdown backticks inside an unquoted heredoc.
- Recovery: rewrite the file with a quoted heredoc; read it back; regenerate manifest.
- This failure evidence is retained; it is not converted to PASS.
