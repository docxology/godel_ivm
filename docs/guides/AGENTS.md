# Contributor guide for usage guides

Keep the [guide index](README.md) aligned with the [current quickstart](quickstart-current.md). Use the top-level `run.py` for supported CLI examples and run from the repository root so the loader finds `configs/`. [CLI source](../../run.py)

Verify the shapes and numeric frequencies shown in commands with `run.py list`. Use `MPLBACKEND=Agg` and an explicit output path with an existing parent directory for a file-only plot. Use temporary paths for tests that create files. [Troubleshooting](troubleshooting.md)

Describe the CLI's visualizer initialization accurately and use the Python coordinate API when explaining deferred plotting imports. For manuscript instructions, link to the pinned recipe and its geometry fixture. [API index](../api/README.md) · [Manuscript build](../reproduce.md)
