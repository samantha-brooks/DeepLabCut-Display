# DeepLabCut-Display v1.1 — Quickstart Guide

Welcome to **DeepLabCut-Display v1.1**, a companion tool for visualizing and analyzing DeepLabCut pose estimation output. This guide gets you up and running in minutes.

---

## What You Need

- A DeepLabCut-labeled video (`.mp4`, `.avi`, etc.)
- The corresponding DLC data file (`.xlsx` or `.csv`) — the coordinate output from your DLC model
- Windows 10/11 (64-bit)

---

## Installation

### Option A — Standalone Executable (Recommended for beta testers)

1. Download `DeepLabCut-Display.exe` from the release link your collaborator sent you.
2. Double-click to run. No Python or installation required.
   > Windows may show a "Windows protected your PC" warning the first time — click **More info → Run anyway**.

### Option B — Run from Source

If you have Python (3.8+) installed:

```
git clone https://github.com/jakeshirey/DeepLabCut-Display.git
cd DeepLabCut-Display
python -m venv virt
virt\Scripts\activate.bat        # Windows
pip install -r requirements.txt
python mainGUI.py
```

---

## The Interface at a Glance

The window is split into two panels:

| Left | Right |
|------|-------|
| **Video Player** — plays your labeled video | **Data Display** — plots landmark coordinates |

The two panels are synchronized: scrubbing the video slider moves the graph cursor, and clicking on the graph jumps the video to that frame.

---

## Step-by-Step Workflow

### 1. Load Your Data File

- Click **Load Data** in the Data Display panel.
- Select your DLC output file (`.xlsx` or `.csv`).
- The landmark coordinate traces will appear in the graph.

### 2. Load Your Video

- Click **Load Video** in the Video Player panel.
- Select the labeled video that matches your data file.
- Use **Play / Pause** or drag the slider to scrub through.

### 3. Explore the Data

- **Scrub the slider** — the graph cursor follows the video frame.
- **Click on the graph** — the video jumps to that frame.
- Use the landmark selector in the Data Display to show/hide individual traces.

### 4. Calculate Gait Parameters (Optional)

- Click **Calculate Gait Parameters**.
- A dialog will open with two sections:

#### Landmark Mapping
Match the anatomical labels on the left to your DLC keypoint names on the right (the dropdown lists every column in your data file). You only need to fill in the landmarks required for the parameters you plan to calculate.

#### Choose Parameters
Select any combination of:

| Parameter | What it measures |
|-----------|-----------------|
| Head Length | Nostril → Poll distance each frame |
| Neck Length | Poll → Withers distance each frame |
| Right Hind Cannon Length | Hock → Hind Fetlock distance |
| Right Fore Cannon Length | Knee → Fore Fetlock distance |
| Right Hind Croup to Hoof Length | Croup → Hind Hoof distance |
| Right Fore Withers to Hoof Length | Withers → Fore Hoof distance |
| Hind Fetlock Angle | Fetlock joint angle (hind) |
| Fore Fetlock Angle | Fetlock joint angle (fore) |
| Back Angle | Withers–MidBack–Croup angle |
| Hind Limb Swing Angle | Hind limb angle from vertical |
| Fore Limb Swing Angle | Fore limb angle from vertical |
| Speed | Withers speed in pixels/frame |
| Stride Duration | Frames between successive footstrikes |
| Duty Factor | Fraction of stride spent in stance |

#### Stride / Duty Factor Keypoint *(new in 2.0)*
When **Stride Duration** or **Duty Factor** is selected, a dropdown lets you choose which keypoint to use for footstrike detection. A distal limb point — **hoof, fetlock, or hock** — works best. The algorithm filters the x-trajectory of that keypoint and detects footstrike events automatically.

#### Summary Statistics
Check **Include Summary Statistics** to append min, max, mean, and standard deviation rows to the output.

- Click **Calculate** and choose where to save:
  - A **stride CSV** (one row per stride, with start frame, end frame, stride length, duty factor)
  - A **gait parameters CSV** (one row per frame for all other metrics)

---

## Tips for Best Results

- **Match video and data carefully.** The tool assumes frame numbers align between the two files. If your DLC output was trimmed, trim the video to match.
- **Footstrike detection works best on a distal landmark** that has a clear back-and-forth motion during each stride — hoof, fetlock, or hock are all good choices depending on your model.
- **Landmark mapping is flexible** — you only need to assign the landmarks relevant to the parameters you selected. Leave others as "Unselected."
- **Units are in pixels.** Speed and distances are relative to your video resolution. To convert to real-world units, divide by a pixels-per-meter calibration factor measured from a reference object in frame.

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| Video won't load | Ensure the video codec is supported (H.264 `.mp4` works best). |
| No data columns appear | Check that your file is `.xlsx` or `.csv` with DLC-format column headers. |
| Stride detection finds too many / too few strides | Try a different keypoint (e.g. switch from hock to hoof). |
| App closes immediately on launch | Check `app.log` in the same folder as the `.exe` for error details. |

---

## Packaging for a Friend (Sending a Beta Build)

See the section below — your collaborator can send you an `.exe` built with PyInstaller. No Python needed on the receiving end.

---

*DeepLabCut-Display was developed at the University of Florida Department of Animal Sciences. DeepLabCut is developed by the Mathis Lab: https://github.com/DeepLabCut/DeepLabCut*
