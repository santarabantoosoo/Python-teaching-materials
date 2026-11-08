# Incomplete apps

Gradio mini-apps used in class, each one missing exactly one idea so the
lesson can fill it in.

## `app.py` — AI Challenge Mini (if/else, no loop)

Same single Science question as `ai_challenge_no_if_app`, but now the
**Check** button is wired to an `if/else` decision:

- `if picked is None` → ask the student to pick a choice, game keeps running.
- `if picked.startswith(CORRECT_LETTER)` → "Correct!", else → "Not quite."
- After that one decision the radio and the button are disabled.

**Missing on purpose:** there is no `while` loop, so the game stops after a
single question. Adding the loop is the next exercise.

Run locally:

```bash
pip install -r requirements.txt
python app.py
```

Note: `import spaces` is the ZeroGPU hosting adapter used on Hugging Face
Spaces; it only exists inside a Space container.

## `ai_challenge_if_else.py` — the same app as a marimo notebook

Marimo version of the lesson above, with the plain-Python logic shown at the
bottom of the notebook.

- 🌐 Deployed (GitHub Pages): https://santarabantoosoo.github.io/Python-teaching-materials/incomplete_apps/
- [![Open in molab](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/santarabantoosoo/Python-teaching-materials/blob/main/incomplete_apps/ai_challenge_if_else.py)

Run / edit / re-export:

```bash
uvx marimo run ai_challenge_if_else.py      # or: uvx marimo edit ...
uvx marimo export html-wasm ai_challenge_if_else.py --single-file \
     --mode run --execute -o index.html -f
```
