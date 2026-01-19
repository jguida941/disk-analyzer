"""GUI for the Disk Analyzer application."""
from datetime import datetime
import sys
from PyQt6.QtCore import QThread, pyqtSignal
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLineEdit,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QFileDialog, 
    QHeaderView
)

from scanner import scan_directory
from analyzer import analyze_files
from formatter import format_bytes_to_human_readable


class ScanWorker(QThread):
    """Worker thread for scanning directories."""
    # Signal that sends results when done
    finished = pyqtSignal(list, list, list, list)

    def __init__(self, path):
        super().__init__()
        self.path = path

    def run(self):
        # Give the user feedback on the progress of the scan
        print(f"Starting scan of {self.path}...")
        results = scan_directory(self.path)
        print(f"Found {len(results)} files, analyzing...")
        top_folders, top_types, recent, suspicious = analyze_files(results)
        self.finished.emit(top_folders, top_types, recent, suspicious)


class MainWindow(QMainWindow):
    """Main window for the Disk Analyzer GUI application."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Disk Analyzer")
        self.setMinimumSize(800, 600)

        self._setup_ui()
        self._setup_path_bar()
        self._setup_tables()
        self._setup_tabs()
        self._setup_status_bar()
        self._apply_theme()

    def _setup_ui(self):
        """Create central widget and main layout."""
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)

    def _setup_path_bar(self):
        """Create path input, browse button, and scan button."""
        path_layout = QHBoxLayout()

        # Path input field
        self.path_input = QLineEdit()
        self.path_input.setPlaceholderText("Enter path to scan...")
        path_layout.addWidget(self.path_input)

        # Browse button
        self.browse_button = QPushButton("Browse")
        self.browse_button.clicked.connect(self.browse_path)
        path_layout.addWidget(self.browse_button)

        # Scan button
        self.scan_button = QPushButton("Scan")
        self.scan_button.clicked.connect(self.run_scan)
        path_layout.addWidget(self.scan_button)

        self.main_layout.addLayout(path_layout)

    def _setup_tables(self):
        """Create the four result tables."""
        # Folders table
        self.folders_table = QTableWidget()
        self.folders_table.setColumnCount(2)
        self.folders_table.setHorizontalHeaderLabels(["Folder", "Size"])
        self.folders_table.horizontalHeader().setStretchLastSection(True)
        self.folders_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)

        # File types table
        self.types_table = QTableWidget()
        self.types_table.setColumnCount(2)
        self.types_table.setHorizontalHeaderLabels(["Extension", "Size"])
        self.types_table.horizontalHeader().setStretchLastSection(True)
        self.types_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)

        # Recent files table
        self.recent_table = QTableWidget()
        self.recent_table.setColumnCount(3)
        self.recent_table.setHorizontalHeaderLabels(["File", "Size", "Modified"])
        self.recent_table.horizontalHeader().setStretchLastSection(True)
        self.recent_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)

        # Suspicious files table
        self.suspicious_table = QTableWidget()
        self.suspicious_table.setColumnCount(2)
        self.suspicious_table.setHorizontalHeaderLabels(["File", "Size"])
        self.suspicious_table.horizontalHeader().setStretchLastSection(True)
        self.suspicious_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)

    def _setup_tabs(self):
        """Create tab widget and add tables as tabs."""
        self.tabs = QTabWidget()
        self.tabs.addTab(self.folders_table, "Top Folders")
        self.tabs.addTab(self.types_table, "File Types")
        self.tabs.addTab(self.recent_table, "Recent Files")
        self.tabs.addTab(self.suspicious_table, "Suspicious")
        self.main_layout.addWidget(self.tabs)

    def _setup_status_bar(self):
        """Create the status label."""
        self.status_label = QLabel("Ready")
        self.main_layout.addWidget(self.status_label)

    def _apply_theme(self):
        """Apply the application theme/stylesheet."""
        from theme import STYLESHEET
        self.setStyleSheet(STYLESHEET)

    def browse_path(self):
        """Open file dialog to select a directory."""
        path = QFileDialog.getExistingDirectory(self, "Select Directory")
        if path:
            self.path_input.setText(path)

    def run_scan(self):
        """Run the scan and display results using a background thread."""
        path = self.path_input.text()
        self.status_label.setText("Scanning...")

        # Create worker and store it so it doesn't get deleted                     
        self.scan_worker = ScanWorker(path)      

        # When worker finishes, call display_results with the results              
        self.scan_worker.finished.connect(self.display_results)        
                                                                                         
        # Start the background thread                                              
        self.scan_worker.start() 

    def display_results(self, top_folders, top_types, recent, suspicious):
        """Display results in the tables."""
        self.status_label.setText("Ready")
        self.folders_table.setRowCount(len(top_folders))
        self.types_table.setRowCount(len(top_types))
        self.recent_table.setRowCount(len(recent))
        self.suspicious_table.setRowCount(len(suspicious))

        # Populate the tables with the results
        for i, (folder, size) in enumerate(top_folders):
            self.folders_table.setItem(i, 0, QTableWidgetItem(folder))
            self.folders_table.setItem(i, 1, QTableWidgetItem(format_bytes_to_human_readable(size)))
        for i, (file_type, size) in enumerate(top_types):
            self.types_table.setItem(i, 0, QTableWidgetItem(file_type))
            self.types_table.setItem(i, 1, QTableWidgetItem(format_bytes_to_human_readable(size)))
        for i, file in enumerate(recent):
            self.recent_table.setItem(i, 0, QTableWidgetItem(file['path']))
            self.recent_table.setItem(i, 1, QTableWidgetItem(format_bytes_to_human_readable(file['size'])))
            self.recent_table.setItem(i, 2, QTableWidgetItem(datetime.fromtimestamp(file['modified_time']).strftime('%Y-%m-%d %H:%M')))
        for i, file in enumerate(suspicious):
            self.suspicious_table.setItem(i, 0, QTableWidgetItem(file['path']))
            self.suspicious_table.setItem(i, 1, QTableWidgetItem(format_bytes_to_human_readable(file['size'])))

def main():
    """Main entry point for the GUI application."""
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
