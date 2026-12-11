# samecall

Agents burn a quota repeating the same command. samecall reads a call log and exits 1 when the last three non-empty lines are identical.

```
python samecall.py calls.txt
```

`calls.txt` in the run below was three lines of `git status`.

```
samecall: last three calls are identical: git status
```

Exit code is `1` on a repeat, `0` otherwise. It does not run the calls.

```
python -m unittest test_samecall.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): a window other than three, and ignoring arguments that are only a timestamp.
