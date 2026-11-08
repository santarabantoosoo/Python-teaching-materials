# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo",
# ]
# ///
"""AI Challenge Mini — marimo app (if/else, no loop).

Run:    uvx marimo run ai_challenge_if_else.py
Edit:   uvx marimo edit ai_challenge_if_else.py
Export: uvx marimo export html-wasm ai_challenge_if_else.py -o index.html
Serve:  uv run python -m http.server --directory .  # preview the WASM build

Same single Science question as the Gradio app.py in this folder:
the Check button runs an if/else decision and then the game stops.
There is deliberately no while loop, so no second question is ever loaded.
"""

import marimo

__generated_with = "0.25.1"
app = marimo.App()


with app.setup:
    import marimo as mo

    SUBJECT = "Science"
    QUESTION = "Which gas do plants take in during photosynthesis?"
    OPTIONS = ["A. Oxygen", "B. Nitrogen", "C. Carbon dioxide", "D. Hydrogen"]
    CORRECT_LETTER = "C"
    EXPLANATION = "Plants take in carbon dioxide and release oxygen during photosynthesis."

    MESSAGES = [
        "Not quite. Correct answer: C.",
        "Correct! Great job!",
    ]

    INTRO = "Awaiting decision logic. Pick one choice, then press Check."
    FINISHED = "Game over after 1 question. Reload the page to play again."


# ---------- pure decision logic (same if/else as the Gradio app) ----------


@app.function
def check_answer(picked):
    """Run the if/else decision, then stop (no loop to ask again)."""
    if picked is None:
        # Nothing chosen yet: keep the game running, raise nothing.
        return "Pick one choice first.", None

    if picked.startswith(CORRECT_LETTER):
        message = MESSAGES[1]
        correct = True
    else:
        message = MESSAGES[0]
        correct = False

    # No while loop here: after this single decision the game stops.
    return f"{message} {EXPLANATION}", correct


# ---------- state (accumulated answer memory) ----------


@app.cell
def _(mo):
    get_result, set_result = mo.state(None, allow_self_loops=True)
    return get_result, set_result


# ---------- game view: one question, one if/else, then stop ----------


@app.cell
def _(EXPLANATION, FINISHED, INTRO, MESSAGES, OPTIONS, QUESTION, check_answer, get_result, mo, set_result):
    choice = mo.ui.radio(OPTIONS, label=QUESTION)
    check_btn = mo.ui.button(
        label="Check",
        kind="success",
        on_click=lambda _: set_result(check_answer(choice.value)),
    )
    restart_btn = mo.ui.button(
        label="🔁 Play again (reload)",
        kind="neutral",
        on_click=lambda _: set_result(None),
    )

    result = get_result()
    if result is None:
        message, correct = INTRO, None
    else:
        message, correct = result

    parts = [
        mo.md("# 🧪 AI Challenge Mini"),
        mo.md("One Science question. Pick one choice, then press Check."),
        mo.md("Current step: **if/else** gives the result, then the game stops."),
    ]

    if correct is None:
        # Still playing: show the controls.
        parts += [choice, check_btn, mo.md(f"**Result:** {message}")]
    else:
        # Decided: no while loop, so nothing loads a second question.
        parts += [
            mo.callout(
                f"{message}\n\n💡 {EXPLANATION}",
                kind="success" if correct else "danger",
                title="Result",
            ),
            mo.md(f"🛑 **{FINISHED}**"),
            mo.md(
                "Missing on purpose: there is no `while` loop, "
                "so the app never asks a second question."
            ),
            restart_btn,
        ]

    mo.vstack(parts)
    return


# ---------- student logic panel (what the Gradio app.py looks like) ----------


@app.cell
def _(mo):
    spec_logic = """choice = input("Pick A, B, C or D: ")
result = "Awaiting decision logic."

if choice is not None:
    if choice.startswith("C"):
        result = "Correct! Great job!"
    else:
        result = "Not quite. Correct answer: C."

# Planned gap: no while loop, so this runs exactly once.
print(result)"""
    mo.vstack([
        mo.md("---"),
        mo.md("## 👀 The same logic in plain Python (from app.py)"),
        mo.md(f"```python\n{spec_logic}\n```"),
    ])
    return


if __name__ == "__main__":
    app.run()
