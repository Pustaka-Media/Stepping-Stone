# Pipeline R13 — Rumpun 07 (Buku 34–38)

This executor-local `blueprint_tools` package is intentionally isolated from the legacy `WORKSPACE_EXECUTOR/blueprint_tools` module, which targets Buku 07–11. It accepts only the five R07 target paths and writes Markdown only from a checked structured spec.

From this directory, run:

```sh
python3 -B -m blueprint_tools run \
  "../Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_07_TERAPAN_KOMPUTASI/spec_buku_34_r13.json"
```

Use `validate <spec.json>` to compare the target to its canonical render. `export <spec.json> --target <target.md> --keluar <mirror.json>` produces a local JSON mirror only after an exact render comparison. `run` refuses to overwrite a target unless its current hash matches the registered pre-build baseline, the expected render, or a previously validated R13 export mirror whose baseline hash and canonical render exactly match the target. The builder validates that prior mirror before allowing an update; this supports an auditable rebuild without accepting arbitrary target edits.

The renderer checks the R07 source IDs, 18–24 chapter range, substantive 5–7 subchapter variation, one Brief per subchapter, seven required labels plus an optional misconception label, and target scope. Its checks are executor-local and are not an independent audit.
