# ProjectRobot2 — Face Recognition Robot

Project Semester 5 (IoT) · micro:bit V2 · K210 vision module · MakeCode

Author: **Liu Tingyuan (20248380015)** — single-person project

## What the robot does

- Registers three faces on the K210 vision module (IDs 0, 1, 2).
- Recognises a registered face and returns its ID.
- Shows the ID on the micro:bit LED matrix.
- Plays a different melody for each ID.
- A Python program hashes each recognised face ID with a random salt and SHA-256, and verifies the stored record.

## Repository layout

| Folder | Contents |
|---|---|
| `reports/` | Technical Report, Socio-Technical Analysis Report, Career Development Plan |
| `presentation/` | 11-slide presentation for the 5-minute talk (slide 7 = video, slide 9 = hash) |
| `agile/` | Task board (backlog, tasks, sprints, burndown chart) |
| `code/` | `face_hash.py`, hash demo and the compiled micro:bit program |
| `figures/` | Architecture, program flow, burndown, hash flow, hash output, code screenshot |
| `docs/` | English narration (`narration.txt`) |
| `templates/` | Official Tech Report cover page |

## Running the robot

1. Open the MakeCode project **Face** in MakeCode for micro:bit.
2. The project uses the **K210 vision module** extension.
3. Register each person on the module (IDs 0, 1, 2).
4. Download to the micro:bit V2.

> The compiled program is included as `code/microbit-face-rec.hex`. The JavaScript view is in `figures/fig_code.png`; if the MakeCode project is edited, download a new `.hex` and replace this file. The program is documented in `code/README.md`.

## Running the hash program

```powershell
cd code
python face_hash.py --demo
```

The demo enrols IDs 0, 1, 2, verifies them, changes one character of a stored digest, shows `FAIL`, and restores the record. Records are stored in `face_db.json`. No face image is stored.

Optional serial mode:

```powershell
python face_hash.py --serial COM3
```

This needs `pyserial` and a serial line from the robot; without it, use `--demo`.

## Reports

The reports are working drafts. Add the remaining photo and Git-graph figures and the video link before converting them to PDF with the official cover page. The test section uses qualitative verification; no formal test data was collected.

- Technical report: `reports/Tech_Report_DRAFT.docx`
- Socio-technical report: `reports/Socio-Technical_Report_DRAFT.docx`
- CDP: `reports/CDP_Report_TEMPLATE.docx` (personal sections still to be completed)

## Links

- GitHub: https://github.com/LiuTy233/ProjectRobot2_2026
- Demo video: [bilibili link]

## Data-protection note

The salted SHA-256 program protects the **face ID records** on the PC. It does not encrypt the face templates stored inside the closed K210 firmware; this limitation is stated in the reports.
