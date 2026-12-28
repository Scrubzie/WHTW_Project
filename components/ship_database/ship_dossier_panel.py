from PySide6.QtWidgets import QHBoxLayout, QWidget, QVBoxLayout, QListWidget, QLabel, QFrame, QStackedWidget

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap, QPainter, QColor, QPainterPath

class ShipDossierPanel(QFrame):
    def __init__(self, ship_data):
        super().__init__()
        self.setObjectName("ship_dossier_panel")
        self.ship_data = ship_data

        self.init_ui()

    def init_ui(self):
        self.create_widgets()
        self.create_layouts()
    
    def create_widgets(self):
        self.create_header_widgets()
        self.create_ship_info_header_widgets()

    def create_layouts(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(15, 15, 15, 10)
        self.main_layout.setSpacing(12)
        self.content_stack = QStackedWidget()
        self.create_no_ship_page()
        self.create_ship_info()

        # Create Layouts
        self.create_header_layout()
        self.create_header_divider()
        self.create_ship_info_header_layout()

        # Assembling Content Stack
        self.content_stack.addWidget(self.no_ship_page)
        self.content_stack.addWidget(self.ship_info_page)

        # Assemble Layouts
        self.main_layout.addLayout(self.header_layout)
        self.main_layout.addWidget(self.header_divider)
        self.main_layout.addLayout(self.ship_info_header_layout)
        self.main_layout.addWidget(self.content_stack)
        
        self.main_layout.addStretch()

    # Header
    def create_header_widgets(self):
        self.title_label = QLabel("IMPERIAL NAVY // Ship Dossier")
        self.title_label.setObjectName("ship_dossier_header_title")

        self.icon = QLabel()
        self.icon.setFixedSize(45, 45)
        self.icon.setAlignment(Qt.AlignCenter)

        pixmap = QPixmap("assets\\images\\symbol.png")

        painter = QPainter(pixmap)
        painter.setCompositionMode(QPainter.CompositionMode_SourceIn)
        painter.fillRect(pixmap.rect(), QColor("#C5A66A"))
        painter.end()

        self.icon.setPixmap(
            pixmap.scaled(
                45, 45,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

    def create_header_layout(self):
        self.header_layout = QHBoxLayout()
        self.header_layout.addWidget(self.icon)
        self.header_layout.addWidget(self.title_label)

    # Divider
    def create_header_divider(self):
        self.header_divider = QFrame()
        self.header_divider.setObjectName("header_divider")
        self.header_divider.setFixedHeight(1)

    # Ship Info Header

    def create_ship_info_header_widgets(self):
        self.ship_name_label = QLabel()
        self.ship_name_label.setObjectName("ship_name_label")

        self.ship_points_label = QLabel()
        self.ship_points_label.setObjectName("ship_points_label")

        self.ship_class_label = QLabel()
        self.ship_class_label.setObjectName("ship_class_label")

    def create_ship_info_header_layout(self):
        self.ship_info_header_layout = QHBoxLayout()

        # Left side
        self.ship_details_layout = QVBoxLayout()
        self.ship_details_layout.addWidget(self.ship_name_label)
        self.ship_details_layout.addWidget(self.ship_points_label)

        # Right side
        self.ship_info_header_layout.addLayout(self.ship_details_layout)
        self.ship_info_header_layout.addStretch()
        self.ship_info_header_layout.addWidget(self.ship_class_label)

    # Ship info
    def create_ship_info (self):
        self.ship_info_page = QFrame()
        self.ship_info_page.setObjectName("ship_dossier_content")

        self.ship_info_layout = QVBoxLayout()
        self.ship_info_layout.setContentsMargins(0, 0, 0, 0)
        self.ship_info_layout.setSpacing(0)
        self.ship_info_layout.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        self.ship_info_page.setLayout(self.ship_info_layout)

        self.ship_image = RoundedImageLabel(radius=4)
        self.ship_image.setObjectName("ship_image")
        self.ship_image.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self.ship_image.setFixedSize(350, 350)

        self.ship_info_layout.addWidget(self.ship_image)

    # Called by ShipDatabase (Parent)
    def set_ship(self, ship_id):

        if not ship_id:
            self.content_stack.setCurrentWidget(self.no_ship_page)
            self.ship_name_label.setText("")
            self.ship_points_label.setText("")
            self.ship_class_label.setText("")
        else:
            self.content_stack.setCurrentWidget(self.ship_info_page)


        ship = next(
            (ship for ship in self.ship_data["ships"]
            if ship["id"] == ship_id),
            None
        )

        if not ship:
            return

        self.ship_name_label.setText(ship["name"])
        self.ship_points_label.setText(f'{ship["points"]} Points')
        self.ship_class_label.setText(ship["class"])
        pixmap = QPixmap(ship["image"])

        if not pixmap.isNull():
            self.ship_image.setPixmap(
                pixmap.scaled(
                    self.ship_image.size(),
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
            )
        else:
            self.ship_image.clear()

    def create_no_ship_page(self):
        self.no_ship_page = QFrame()
        self.no_ship_page.setObjectName("ship_dossier_content")

        layout = QVBoxLayout(self.no_ship_page)

        placeholder = QLabel("SELECT A VESSEL TO VIEW ITS DOSSIER")
        placeholder.setAlignment(Qt.AlignCenter)

        layout.addWidget(placeholder)


class RoundedImageLabel(QLabel):
    def __init__(self, radius=10, parent=None):
        super().__init__(parent)
        self.radius = radius

    def setPixmap(self, pixmap):
        self.original_pixmap = pixmap
        super().setPixmap(pixmap)
        self.update()

    def paintEvent(self, event):
        if not hasattr(self, "original_pixmap"):
            return

        if self.original_pixmap.isNull():
            return

        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)

        path = QPainterPath()
        path.addRoundedRect(
            self.rect(),
            self.radius,
            self.radius
        )

        painter.setClipPath(path)

        scaled = self.original_pixmap.scaled(
            self.size(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )

        painter.drawPixmap(
            0,
            0,
            scaled
        )