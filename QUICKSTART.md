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

#### Distances
Click **+ Add Distance** for each measurement you want. Each row has:
- An optional label (e.g. "Neck Length")
- Two keypoint dropdowns — pick the start and end point

The tool calculates the Euclidean distance between the two keypoints every frame.

#### Angles
Click **+ Add Angle** for each joint or segment angle you want. Each row has:
- An optional label (e.g. "Fetlock Angle")
- Three keypoint dropdowns — **Vertex** (the joint), **Point 1**, **Point 2**

Angles are the interior angle (0–180°) at the vertex between the two rays. This is rotation-invariant, so it works regardless of which direction the animal is travelling.

#### Speed
Check **Include speed** and pick a keypoint (typically Withers). Reports the magnitude of frame-to-frame displacement in pixels/frame.

#### Summary Statistics
Check **Include Summary Statistics** to append min, max, mean, and standard deviation rows to the output.

- Click **Calculate** and choose where to save:
  - A **stride CSV** (one row per stride, with start frame, end frame, stride length, duty factor)
  - A **gait parameters CSV** (one row per frame for all other metrics)

---

## Tips for Best Results

- **Match video and data carefully.** The tool assumes frame numbers align between the two files. If your DLC output was trimmed, trim the video to match.
- **Units are in pixels.** Speed and distances are relative to your video resolution. To convert to real-world units, divide by a pixels-per-meter calibration factor measured from a reference object in frame.

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| Video won't load | Ensure the video codec is supported (H.264 `.mp4` works best). |
| No data columns appear | Check that your file is `.xlsx` or `.csv` with DLC-format column headers. |
| App closes immediately on launch | Check `app.log` in the same folder as the `.exe` for error details. |

---

## Packaging for a Friend (Sending a Beta Build)

See the section below — your collaborator can send you an `.exe` built with PyInstaller. No Python needed on the receiving end.

---

*DeepLabCut-Display was developed at the University of Florida Department of Animal Sciences. DeepLabCut is developed by the Mathis Lab: https://github.com/DeepLabCut/DeepLabCut*
