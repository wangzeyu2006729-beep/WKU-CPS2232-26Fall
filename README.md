# WKU-CPS2232-26Fall

**Wenzhou-Kean University · CPS2232 · Ehimwenma, K. · Fall 2026 (26Fall)**

[Practice online](https://wangzeyu2006729-beep.github.io/WKU-CPS2232-26Fall/) · Other courses: [MATH3700](https://wangzeyu2006729-beep.github.io/WKU-MATH3700-26Fall/) · [CPS2390](https://wangzeyu2006729-beep.github.io/WKU-CPS2390-26Fall/)

251 de-duplicated questions from two question banks, three past exam papers, Assignment 1 and classroom revision hints, grouped by Lecture 1–14: 61 true/false, 76 multiple choice, 63 fill-in-the-blank and 51 essay questions, each with an answer, a Chinese explanation and its source. This is one of the repository owner's Fall 2026 courses at WKU. All three course sites use a compact dark interface and independent browser progress.

## Course information

| Field | Details |
|---|---|
| University | Wenzhou-Kean University (WKU) |
| Course | CPS2232 Data Structures and Algorithms |
| Instructor | Ehimwenma, K. |
| Semester | Fall 2026 (26Fall) |

Use the course selector at the top to switch between MATH3700, CPS2390 and CPS2232. Questions are in English; controls and study notes are in Chinese. This is an independent revision aid, not an official university site or a statement of instructor endorsement.

## Practising past papers or the bank

The **试卷** menu selects one source:

| Source | Questions | Order |
|---|---:|---|
| 全部来源 | 251 | Lecture order |
| 题库（A+B） | 176 | Lecture order |
| 2023/24 Spring Mid-Term | 37 (original Q1–39) | Original paper numbering |
| 2025 Fall Exam | 30 (original Q1–34) | Original paper numbering |
| 2026 Fall Final Exam | 47 (original Q1–47) | Original paper numbering |

It combines with the question-type tabs, the lecture menu, random practice, incorrect-answer review and bookmarks. When a past paper is selected, each question also shows its original number, for example `24春期中 第 18 题`. Grouped sub-questions (24 春 Q36–38, 25 秋 Q31–33) are one essay; 25 秋 Q13 and Q20 are the same question on the paper and appear once.

## Coverage by lecture

| Lecture | Topic | TF | MC | Fill | Essay | Total |
|---|---|---:|---:|---:|---:|---:|
| 1 | Recursion | 1 | 3 |  | 4 | 8 |
| 2 | Objects, classes & references | 3 | 5 | 8 | 2 | 18 |
| 3 | Generics | 3 | 8 | 3 | 2 | 16 |
| 4 | ADTs, interfaces, lambda & lists | 13 | 4 | 3 | 2 | 22 |
| 5 | Stacks & queues | 4 | 7 | 7 | 2 | 20 |
| 6 | Sets, maps & hash tables | 25 | 17 | 11 | 1 | 54 |
| 7 | List implementation |  | 1 | 2 | 1 | 4 |
| 8 | Heaps & priority queues | 3 | 6 | 7 | 1 | 17 |
| 9 | Hashing | 1 | 10 | 5 | 7 | 23 |
| 10 | Analysis of algorithms | 4 | 1 | 9 | 4 | 18 |
| 11 | Sorting |  |  | 1 | 10 | 11 |
| 12 | Dynamic programming |  |  |  |  | 0 |
| 13 | BST & AVL trees | 2 | 4 | 6 | 9 | 21 |
| 14 | Red-black trees | 2 | 10 | 1 | 6 | 19 |
| **Total** | | **61** | **76** | **63** | **51** | **251** |

Lecture 12 has no matching question in the supplied banks or papers.

## Practice controls

- Practice, search, progress, bookmarks and incorrect-answer review cover the full course. Use the lecture, source and question-type filters to narrow a session.
- Labels show lecture, type and number: `L13-TF01`, `L13-MC01`, `L13-FB01`, `L13-ES01`. Search a complete label or keyword; Chinese keywords also work.
- True/false and choice questions are graded automatically. Concept questions show short Chinese and English answers after submission. Questions marked **多选题** accept multiple selections. New attempts earn credit for selecting the full correct set. Existing grades keep the scoring rule in effect when the answer was submitted.
- Fill and essay questions accept an optional draft. **查看答案与讲解** reveals the reference answer — essays include tree diagrams, code and step tables — then **答对了** or **需巩固** records a self-assessment. Revealing alone does not count as completion.
- Keyboard: `1`–`6` or `A`–`F` select; `Enter` confirms; arrow keys navigate; `S` bookmarks.

## Sources and answer basis

| Tag | Source |
|---|---|
| 题库A | `Stud_Bank.pdf`, 16 pages, with a senior student's highlighted answers |
| 题库B | `2025.12.8 stud bank DSA Bank.pdf`, 24 pages, no answers; extends 题库A |
| 24春期中 | 2023/24 Spring Mid-Term Exam, 7 photos with the instructor's marking |
| 25秋考试 | 2025 Fall exam, 4 photos, no answers |
| 26秋期末 | 2026 Fall final exam, supplied photos of pages 1–5, covering Q1–47 |
| 课堂 | Classroom photos and revision hints (会考): String hashCode, the N = 20 modulo hash table, quick sort with first- and last-element pivots, the queue size formula |
| 作业1 | `AS CPS2232 DSA_Unit1-4`, Assignment 1 (Units 1–4); the original DOCX supplies the diagram for Q4 |

Questions were transcribed from the page images. Variants that differ only in numbers (for example HashSet capacity 28 / 24 / 10, or `67 >> 4` / `67 >> 3`) are separate questions; exact duplicates appear once with every source listed.

The 2026-12-06 source audit covered all 40 PDF pages. It restored two choice variants from 题库B (the BST formula on p. 3 and the red-black tree properties across pp. 19–20). It also corrected attribution for the exponential sorting and double-hashing fill-ins. Assignment 1 Q4 was recovered from the DOCX, whose class diagram is missing from the PDF.

Answers follow the lectures and Java/data structures rules. The 2026-10-27 review checked the 201 questions available at the time, including programmatic verification of hash codes, folding, probing, quick-sort partitions, traversals, trees and sums. Where the bank or the exam marking differs, the explanation or note says so: for example L2-TF03 is False although 题库A marks True, and L6-FB03/04/05 give the course formula capacity × load factor together with what `java.util.HashSet` really does (capacity rounded up to a power of two). Multiple-choice questions where several options are genuinely correct use multi-select (L6-MC01, L6-MC07, L6-MC08, L8-MC02, L13-MC03); L9-MC08's option C gets the parentheses the bank dropped. Earlier corrections of 题库A's annotations remain: heap relational property, unbounded wildcard, the two parts of a hash function, the BST search code and the lambda call. BST deletion follows the lecture and uses the largest key in the left subtree when available. Red-black insertion follows Lecture 14, with Case 1 for a red uncle, Cases 2a and 2b for LR and RL, and Cases 3a and 3b for LL and RR.

Tree measurements follow the corresponding slides. References use PDF page numbers.

- Heaps and ordinary BSTs count edges. The root depth and leaf height are both zero. Lecture 8 pp. 44–46, Lecture 11 p. 61, and Lecture 13 pp. 5–6.
- The AVL worked problems use a leaf height of 1 and an empty subtree height of 0. Right minus left is used for the site's worked answers, following Lecture 13 pp. 37–41 and 56. The examples on pp. 47–50 explicitly reverse the subtraction. Rotation cases are named by the path from the unbalanced node, following pp. 56–58.
- A red-black tree has equal black-node counts on paths from a node to its descendant NIL leaves. The worked answers count from after the starting node through the black NIL. Lecture 14 p. 6.

## Progress and privacy

Records stay in the current browser's localStorage under `cps2232-practice-v1`. There is no backend, account, tracking, or answer upload. Each other course uses its own key; switching courses or clearing one course does not clear the others. Different devices, browsers and profiles have independent records. Clearing browser data removes progress.

## Build and offline use

`index.html` embeds the full interface, questions and figures. Download it and open it to practise offline.

```bash
python3 build.py                  # index.html, questions.json, translations.json
python3 content/pdf2232.py        # optional: question and answer PDFs in content/out/pdf (needs Google Chrome)
```

`content/content.py` holds every question, `content/concept_answers.json` holds the short bilingual answers, `content/answers.py` builds essay answers; `content/trees.py` draws the BST, AVL and red-black tree diagrams. `template.html` is the interface; the shared components (`practice_ui.py`, `practice-ui.css`, `practice-ui.js`, `course-catalog.json`, `verify-ui.js`, `verify-course-flow.js`) are kept identical across the three course repositories. See [adding courses](docs/adding-courses.md).

## License and attribution

Application code is provided under the [MIT License](LICENSE). Original course questions retain their respective authors' rights; the code license does not relicense those materials. See [CONTENT_NOTICE.md](CONTENT_NOTICE.md).
