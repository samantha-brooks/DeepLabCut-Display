from PyQt5.QtWidgets import (QDialog, QFileDialog, QLabel, QVBoxLayout, QHBoxLayout,
                              QComboBox, QPushButton, QCheckBox, QApplication, QScrollArea,
                              QWidget, QLineEdit, QGroupBox)
import pandas as pd
import numpy as np
import logging

logging.basicConfig(
    filename='app.log',
    level=logging.DEBUG,
    format='%(asctime)s %(levelname)s:%(message)s'
)


def _extract_keypoints(df: pd.DataFrame) -> list:
    """Return sorted unique keypoint names by stripping _x / _y / _likelihood suffixes."""
    keypoints = set()
    for col in df.columns:
        for suffix in ('_x', '_y', '_likelihood'):
            if col.endswith(suffix):
                keypoints.add(col[:-len(suffix)])
                break
    return sorted(keypoints)


def interior_angle(vertex, point1, point2) -> float:
    """
    Interior angle (0–180°) at vertex between rays to point1 and point2.
    Uses arccos(dot / |v1||v2|) — rotation-invariant, always positive.
    """
    vertex = np.array(vertex, dtype=float)
    v1 = np.array(point1, dtype=float) - vertex
    v2 = np.array(point2, dtype=float) - vertex
    n1 = np.linalg.norm(v1)
    n2 = np.linalg.norm(v2)
    if n1 == 0 or n2 == 0:
        return np.nan
    cos_theta = np.clip(np.dot(v1, v2) / (n1 * n2), -1.0, 1.0)
    return np.degrees(np.arccos(cos_theta))


def distance(point1, point2) -> float:
    return np.linalg.norm(np.array(point2, dtype=float) - np.array(point1, dtype=float))


# ── Row widgets ────────────────────────────────────────────────────────────────

class DistanceRow(QWidget):
    def __init__(self, keypoints: list, parent=None):
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Label (optional)")
        self.name_edit.setFixedWidth(140)
        layout.addWidget(self.name_edit)

        self.kp1 = QComboBox(); self.kp1.addItems(keypoints)
        self.kp2 = QComboBox(); self.kp2.addItems(keypoints)
        if len(keypoints) > 1:
            self.kp2.setCurrentIndex(1)
        layout.addWidget(self.kp1)
        layout.addWidget(QLabel("→"))
        layout.addWidget(self.kp2)

        remove_btn = QPushButton("✕")
        remove_btn.setFixedWidth(28)
        remove_btn.clicked.connect(self._remove)
        layout.addWidget(remove_btn)

    def _remove(self):
        self.setParent(None)
        self.deleteLater()

    def spec(self):
        label = self.name_edit.text().strip() or f"{self.kp1.currentText()} → {self.kp2.currentText()}"
        return label, self.kp1.currentText(), self.kp2.currentText()


class AngleRow(QWidget):
    def __init__(self, keypoints: list, parent=None):
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Label (optional)")
        self.name_edit.setFixedWidth(140)
        layout.addWidget(self.name_edit)

        self.vertex = QComboBox(); self.vertex.addItems(keypoints)
        self.pt1    = QComboBox(); self.pt1.addItems(keypoints)
        self.pt2    = QComboBox(); self.pt2.addItems(keypoints)
        if len(keypoints) > 1:
            self.pt1.setCurrentIndex(1)
        if len(keypoints) > 2:
            self.pt2.setCurrentIndex(2)

        layout.addWidget(QLabel("Vertex:"));  layout.addWidget(self.vertex)
        layout.addWidget(QLabel("Pt 1:"));    layout.addWidget(self.pt1)
        layout.addWidget(QLabel("Pt 2:"));    layout.addWidget(self.pt2)

        remove_btn = QPushButton("✕")
        remove_btn.setFixedWidth(28)
        remove_btn.clicked.connect(self._remove)
        layout.addWidget(remove_btn)

    def _remove(self):
        self.setParent(None)
        self.deleteLater()

    def spec(self):
        v, p1, p2 = self.vertex.currentText(), self.pt1.currentText(), self.pt2.currentText()
        label = self.name_edit.text().strip() or f"Angle {v}–{p1}–{p2}"
        return label, v, p1, p2


# ── Main dialog ────────────────────────────────────────────────────────────────

class ParameterInputDialog(QDialog):
    def __init__(self, items: list, data_frame: pd.DataFrame, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Calculate Gait Parameters")
        self.data = data_frame
        self.keypoints = _extract_keypoints(data_frame)
        if not self.keypoints:
            self.keypoints = items  # fallback to raw column list

        outer = QVBoxLayout(self)

        # ── Distances ──────────────────────────────────────────────────────────
        dist_group = QGroupBox("Distances")
        dist_vbox = QVBoxLayout(dist_group)

        self.dist_scroll_content = QWidget()
        self.dist_rows_layout = QVBoxLayout(self.dist_scroll_content)
        self.dist_rows_layout.setSpacing(4)

        scroll_d = QScrollArea(); scroll_d.setWidgetResizable(True)
        scroll_d.setWidget(self.dist_scroll_content)
        scroll_d.setMinimumHeight(120)
        dist_vbox.addWidget(scroll_d)

        add_dist_btn = QPushButton("+ Add Distance")
        add_dist_btn.clicked.connect(self._add_distance_row)
        dist_vbox.addWidget(add_dist_btn)
        outer.addWidget(dist_group)

        # ── Angles ─────────────────────────────────────────────────────────────
        angle_group = QGroupBox("Angles  (interior angle 0–180° at Vertex)")
        angle_vbox = QVBoxLayout(angle_group)

        self.angle_scroll_content = QWidget()
        self.angle_rows_layout = QVBoxLayout(self.angle_scroll_content)
        self.angle_rows_layout.setSpacing(4)

        scroll_a = QScrollArea(); scroll_a.setWidgetResizable(True)
        scroll_a.setWidget(self.angle_scroll_content)
        scroll_a.setMinimumHeight(120)
        angle_vbox.addWidget(scroll_a)

        add_angle_btn = QPushButton("+ Add Angle")
        add_angle_btn.clicked.connect(self._add_angle_row)
        angle_vbox.addWidget(add_angle_btn)
        outer.addWidget(angle_group)

        # ── Speed ──────────────────────────────────────────────────────────────
        speed_group = QGroupBox("Speed")
        speed_hbox = QHBoxLayout(speed_group)
        self.speed_check = QCheckBox("Include speed (pixels/frame)")
        speed_hbox.addWidget(self.speed_check)
        speed_hbox.addWidget(QLabel("Keypoint:"))
        self.speed_kp = QComboBox(); self.speed_kp.addItems(self.keypoints)
        speed_hbox.addWidget(self.speed_kp)
        speed_hbox.addStretch()
        outer.addWidget(speed_group)

        # ── Summary stats ──────────────────────────────────────────────────────
        stats_hbox = QHBoxLayout()
        self.summ_stats_checkbox = QCheckBox("Include summary statistics  (min, max, mean, SD)")
        stats_hbox.addWidget(self.summ_stats_checkbox)
        outer.addLayout(stats_hbox)

        # ── Calculate ──────────────────────────────────────────────────────────
        calc_btn = QPushButton("Calculate")
        calc_btn.clicked.connect(self._calculate)
        outer.addWidget(calc_btn)

        self.resize(820, 600)

    # ── Row management ─────────────────────────────────────────────────────────

    def _add_distance_row(self):
        row = DistanceRow(self.keypoints, self.dist_scroll_content)
        self.dist_rows_layout.addWidget(row)

    def _add_angle_row(self):
        row = AngleRow(self.keypoints, self.angle_scroll_content)
        self.angle_rows_layout.addWidget(row)

    def _distance_rows(self):
        return [self.dist_rows_layout.itemAt(i).widget()
                for i in range(self.dist_rows_layout.count())
                if isinstance(self.dist_rows_layout.itemAt(i).widget(), DistanceRow)]

    def _angle_rows(self):
        return [self.angle_rows_layout.itemAt(i).widget()
                for i in range(self.angle_rows_layout.count())
                if isinstance(self.angle_rows_layout.itemAt(i).widget(), AngleRow)]

    # ── Calculation ────────────────────────────────────────────────────────────

    def _calculate(self):
        try:
            results = {}

            for row in self._distance_rows():
                label, kp1, kp2 = row.spec()
                results[label] = self._vectorized_distance(kp1, kp2)

            for row in self._angle_rows():
                label, vertex, pt1, pt2 = row.spec()
                results[label] = self._vectorized_angle(vertex, pt1, pt2)

            if self.speed_check.isChecked():
                kp = self.speed_kp.currentText()
                results[f"Speed ({kp})"] = self._speed(kp)

            if not results:
                logging.warning("No metrics selected — nothing to calculate.")
                return

            calc_frame = pd.DataFrame(results, index=self.data.index)

            if self.summ_stats_checkbox.isChecked():
                stats = calc_frame.agg(['min', 'max', 'std', 'mean'])
                stats.index = ['Minimum', 'Maximum', 'Standard Deviation', 'Mean']
                calc_frame = pd.concat([stats, calc_frame])

            save_path, _ = QFileDialog.getSaveFileName(self, "Save Gait Parameters", '', '*.csv')
            if save_path:
                calc_frame.to_csv(save_path)
                logging.info(f"Saved gait parameters to {save_path}")

            self.accept()
        except Exception:
            logging.exception("Error during gait parameter calculation")

    # ── Vectorized helpers ─────────────────────────────────────────────────────

    def _xy(self, keypoint: str):
        x = pd.to_numeric(self.data[keypoint + '_x'], errors='coerce').to_numpy()
        y = pd.to_numeric(self.data[keypoint + '_y'], errors='coerce').to_numpy()
        return x, y

    def _vectorized_distance(self, kp1: str, kp2: str) -> np.ndarray:
        x1, y1 = self._xy(kp1)
        x2, y2 = self._xy(kp2)
        return np.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    def _vectorized_angle(self, vertex: str, pt1: str, pt2: str) -> np.ndarray:
        vx, vy   = self._xy(vertex)
        p1x, p1y = self._xy(pt1)
        p2x, p2y = self._xy(pt2)

        v1x, v1y = p1x - vx, p1y - vy
        v2x, v2y = p2x - vx, p2y - vy

        dot  = v1x * v2x + v1y * v2y
        n1   = np.sqrt(v1x ** 2 + v1y ** 2)
        n2   = np.sqrt(v2x ** 2 + v2y ** 2)

        with np.errstate(invalid='ignore', divide='ignore'):
            cos_theta = np.where((n1 > 0) & (n2 > 0), dot / (n1 * n2), np.nan)

        return np.degrees(np.arccos(np.clip(cos_theta, -1.0, 1.0)))

    def _speed(self, keypoint: str) -> np.ndarray:
        x, y = self._xy(keypoint)
        return np.sqrt(np.gradient(x) ** 2 + np.gradient(y) ** 2)


# ── Standalone test ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)

    df = pd.DataFrame({
        'poll_x': np.random.randn(100),  'poll_y': np.random.randn(100),
        'withers_x': np.random.randn(100), 'withers_y': np.random.randn(100),
        'hoof_x': np.random.randn(100),  'hoof_y': np.random.randn(100),
    })
    gui = ParameterInputDialog([], df)
    gui.show()
    sys.exit(app.exec_())
