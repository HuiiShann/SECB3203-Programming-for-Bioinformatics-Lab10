# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 10
- Student name: Tan Hui Shan
- Matric no: A24CS0197
- Group ID: n\a
- AI level: 1
- Tools cited: - Tools cited: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 27 December 2026, 21:20
- Tool: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com
- Purpose: explain
- Prompt: Explain the overview of lab 10, what should I do in different tasks?
- Output: Explained the four plotting functions in `src/plots.py` (`plot_gc_histogram`, `plot_group_scatter`, `plot_qc_counts`, `save_figure`), the script requirements for `src/make_figures.py`, and the `Axes` inspection tests needed in `tests/test_lab10_plots.py`.
- Verified by: Compared the summary against `SECB3203_lab10_student.docx`, `src/plots.py`, and `tests/test_visible.py`.
- My change: Used the task breakdown as a checklist to implement T1 to T5 in order and verified all labels, units, and zero-based bar axis rules.
- Used in: Overall planning for `src/plots.py`, `src/make_figures.py`, and `tests/test_lab10_plots.py`

## Entry 2

- Date: 27 December 2026, 21:35
- Tool: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com
- Purpose: hint
- Prompt: How do I make sure plot_group_scatter shows every group in the legend and plot_qc_counts starts the y axis at zero even when counts are close together?
- Output: Explained looping over `df.groupby(group)` and passing `label=str(name)` to each `ax.scatter(...)` call before `ax.legend()`, and explicitly setting `ax.set_ylim(bottom=0)` in `plot_qc_counts` while reusing `_axes(ax)` so no extra figure is created.
- Verified by: Ran `python -m pytest` on `tests/test_visible.py` and checked the generated PNGs from `python src/make_figures.py`.
- My change: Implemented all four functions in `src/plots.py` using `_axes(ax)` and `Path(path).parent.mkdir(parents=True, exist_ok=True)` in `save_figure`, and verified no `plt.show()` calls were used.
- Used in: `src/plots.py` (`plot_gc_histogram`, `plot_group_scatter`, `plot_qc_counts`, `save_figure`)

## Entry 3

- Date: 27 December 2026, 21:50
- Tool: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com
- Purpose: tests-plan
- Prompt: How do I use the Agg backend in make_figures.py without triggering ruff errors, and what should I check on the Axes object in tests/test_lab10_plots.py?
- Output: Explained calling `matplotlib.use("Agg")` before importing `matplotlib.pyplot` cleanly for Ruff, closing figures with `plt.close(fig)`, and writing pytest checks for title, axis labels, legend text, bar heights, `ax.get_ylim()[0] == 0`, and saved PNG creation with `tmp_path`.
- Verified by: Ran `python src/make_figures.py` (exit code 0, three PNG files written to `results/`), `python -m pytest` (all tests passed), and `ruff check src` (no issues).
- My change: Wrote `src/make_figures.py` using the QC pass rule (`length >= 500` and `n_count <= 10`) at 150 dpi and added unit tests in `tests/test_lab10_plots.py` inspecting the returned `Axes` objects.
- Used in: `src/make_figures.py` and `tests/test_lab10_plots.py`