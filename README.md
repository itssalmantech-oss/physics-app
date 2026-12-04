# Smart Physics Numerical Solver

A Python and Tkinter desktop application that helps students solve physics numericals step by step, browse formulas, convert units, practise questions, and use scientific notation.

## Run on Windows

1. Install Python 3.10 or later with Tkinter.
2. Open PowerShell in this project folder.
3. Start the application:

   ```powershell
   python main.py
   ```

Run the automated checks with:

```powershell
python -m unittest discover -s tests -v
```

The application works offline and uses only Python's standard library.

## Features

- **Step-by-step numerical solver:** Enter known values in SI units and review Given, Required, Formula, Put Values, Calculation, and Final Answer.
- **Formula Library:** Browse formulas by topic and open one in the solver.
- **Automatic Unit Converter:** Convert common physics measurements as you type.
- **Practice Quiz:** Try beginner or intermediate questions with feedback.
- **Scientific Notation:** View ordinary and scientific forms of a number.
- **About Project:** Review the app purpose, developer, version, and technologies.

The Graph Generator, Formula Dictionary, Solution History, and PDF Export are not included.

Gravitational calculations use `g = 9.81 m/s²`. The solver assumes constant speed for distance/time rearrangements, constant acceleration for the velocity equations, and the stated simplified assumptions for work and electrical relationships. Work and pressure use force magnitudes; kinetic energy uses speed squared; gravitational potential energy uses signed vertical height relative to the chosen reference.

## Project files

- `main.py` — Tkinter interface, navigation, shared colors/fonts, app identity, and About information.
- `physics_formulas.py` — Formula definitions, input checks, calculations, and worked calculation steps.
- `physics_tools.py` — Unit conversion, quiz questions and scoring, and scientific notation.
- `requirements.txt` — No third-party packages are required.
- `tests/` — Automated tests for calculations, solution format, converter, notation, and quiz.

## Editing the application

- Add or change formulas in `FORMULAS` in `physics_formulas.py`. For a new calculation, also update `calculate`, `substitution_for`, and `calculation_for`.
- Edit quiz questions in `QUIZ_QUESTIONS` in `physics_tools.py`.
- Change colors and fonts near the top of `main.py`.
- Change the About text and version near the top of `main.py`.

The app no longer uses Solution History. Any history database created by an earlier version is left untouched; this version does not read or write it.
