# 📊 Seaborn for Beginners — Complete Learning Pack

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-0.12%2B-4C72B0?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Contributions](https://img.shields.io/badge/Contributions-Welcome-brightgreen?style=for-the-badge)

> **A carefully curated collection of 20 Python scripts** that take you from Seaborn zero to Seaborn hero. Each script is self-contained, richly commented, and designed to teach one focused concept at a time.

---

## 📑 Table of Contents

- [About the Project](#about-the-project)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [File Listing](#file-listing)
- [Learning Path](#learning-path)
- [How to Run](#how-to-run)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

---

## 📖 About the Project

**Seaborn for Beginners** is a comprehensive learning pack that covers the Seaborn data-visualization library from the ground up. Whether you're a student, a data analyst breaking into Python, or an experienced developer looking for a quick reference, this collection has something for you.

### Why This Pack?

- ✅ **20 self-contained scripts** — run any file independently, no notebooks required.
- ✅ **Progressive difficulty** — starts with basic plots and builds to real-world projects.
- ✅ **Production-quality code** — thorough comments, type hints, and best practices.
- ✅ **Built-in datasets** — uses Seaborn's bundled datasets, so no external downloads needed.
- ✅ **Interview prep** — dedicated script covering the top 25 visualization interview questions.
- ✅ **Cheat sheet** — a single-file quick-reference for every major Seaborn function.

---

## ⚙️ Prerequisites

| Requirement | Minimum Version |
|-------------|-----------------|
| Python      | 3.8+            |
| pip         | 21.0+           |
| OS          | Windows / macOS / Linux |

A basic understanding of Python (variables, loops, functions) is recommended.

---

## 🚀 Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/seaborn-for-beginners.git
cd seaborn-for-beginners

# 2. (Recommended) Create a virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

All dependencies are pinned with minimum versions in `requirements.txt` to ensure reproducibility.

---

## 📂 File Listing

| #  | File Name                      | Category       | Description                                                      |
|----|--------------------------------|----------------|------------------------------------------------------------------|
| 1  | `01_intro_and_setup.py`        | Beginner       | Introduction to Seaborn, installation check, first plot          |
| 2  | `02_line_plots.py`             | Beginner       | Line plots for time-series and trend analysis                    |
| 3  | `03_bar_charts.py`             | Beginner       | Vertical & horizontal bar charts, grouped bars                   |
| 4  | `04_scatter_plots.py`          | Beginner       | Scatter plots with hue, size, and style encodings                |
| 5  | `05_histograms.py`             | Beginner       | Histograms, bin control, KDE overlays                            |
| 6  | `06_box_plots.py`              | Beginner       | Box plots for distribution comparison                            |
| 7  | `07_violin_plots.py`           | Beginner       | Violin plots combining KDE + box plot info                       |
| 8  | `08_heatmaps.py`               | Intermediate   | Heatmaps, annotations, correlation matrices                      |
| 9  | `09_pair_plots.py`             | Intermediate   | Pairwise relationship exploration with PairGrid                  |
| 10 | `10_facet_grids.py`            | Intermediate   | FacetGrid & catplot for multi-panel figures                      |
| 11 | `11_regression_plots.py`       | Intermediate   | regplot, lmplot, residual plots                                  |
| 12 | `12_kde_plots.py`              | Intermediate   | Kernel Density Estimation — 1D and 2D                            |
| 13 | `13_strip_swarm_plots.py`      | Intermediate   | Strip and swarm plots for categorical data                       |
| 14 | `14_color_palettes.py`         | Intermediate   | Palettes, colormaps, custom color schemes                        |
| 15 | `15_advanced_customization.py` | Advanced       | Themes, contexts, despine, annotations, multi-axes               |
| 16 | `16_project_tips_analysis.py`  | Project        | End-to-end tips dataset analysis dashboard                       |
| 17 | `17_project_titanic_eda.py`    | Project        | Titanic dataset — full exploratory data analysis                 |
| 18 | `cheatsheet.py`                | Reference      | Comprehensive function-by-function Seaborn cheat sheet           |
| 19 | `visualization_guide.py`       | Reference      | Decision guide — which plot type to use and when                 |
| 20 | `interview_questions.py`       | Interview Prep | Top 25 Seaborn & visualization interview Q&A with code          |
|    | `real_world_examples.py`       | Bonus          | 5 real-world analytics scenarios (e-commerce, healthcare, etc.)  |
|    | `requirements.txt`             | Config         | Python package dependencies                                      |
|    | `README.md`                    | Docs           | This file — project overview, instructions, and learning path    |

---

## 🗺️ Learning Path

Follow this recommended path for maximum learning efficiency:

### 🟢 Stage 1 — Beginner (Files 01–07)

Start here if you are new to Seaborn or data visualization in Python.

```
01_intro_and_setup.py  →  02_line_plots.py  →  03_bar_charts.py
        ↓
04_scatter_plots.py  →  05_histograms.py  →  06_box_plots.py  →  07_violin_plots.py
```

### 🟡 Stage 2 — Intermediate (Files 08–14)

Build on the basics with multi-variable plots, grids, and styling.

```
08_heatmaps.py  →  09_pair_plots.py  →  10_facet_grids.py
        ↓
11_regression_plots.py  →  12_kde_plots.py  →  13_strip_swarm_plots.py  →  14_color_palettes.py
```

### 🔴 Stage 3 — Advanced & Projects (Files 15–17)

Apply everything you've learned in real projects.

```
15_advanced_customization.py  →  16_project_tips_analysis.py  →  17_project_titanic_eda.py
```

### 📚 Reference (Anytime)

Use these whenever you need a quick lookup:

```
cheatsheet.py  ·  visualization_guide.py  ·  interview_questions.py  ·  real_world_examples.py
```

---

## ▶️ How to Run

Each script is fully self-contained. Simply run it with Python:

```bash
# Run any individual script
python 01_intro_and_setup.py
python cheatsheet.py
python real_world_examples.py
```

**Tips:**
- Each script will display one or more matplotlib/seaborn figures. Close a figure window to proceed to the next one.
- To save figures instead of displaying them, look for `plt.show()` calls and replace with `plt.savefig("output.png", dpi=300, bbox_inches="tight")`.
- All scripts use Seaborn's built-in datasets (`tips`, `titanic`, `iris`, `penguins`, etc.) or generate synthetic data — no external data files are needed.

---

## 📸 Screenshots

> _Screenshots of sample outputs will be added here._
>
> To generate your own, run any script and take a screenshot of the plot window, or save the figure to disk:
> ```python
> plt.savefig("screenshot_example.png", dpi=150, bbox_inches="tight")
> ```

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. **Fork** the repository
2. **Create** your feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m "Add amazing feature"`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Contribution Ideas

- 🐛 Fix a typo or bug in an existing script
- 📝 Add more comments or explanations
- 🎨 Add new visualization examples
- 📊 Add more real-world datasets/scenarios
- 🌐 Translate comments to other languages

---

## 📄 License

Distributed under the **MIT License**. See below for details.

```
MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 👤 Author

**Seaborn for Beginners** was created with ❤️ to make data visualization accessible to everyone.

- GitHub: [@your-username](https://github.com/your-username)

---

<p align="center">
  <i>If you found this helpful, please ⭐ the repo — it means a lot!</i>
</p>
