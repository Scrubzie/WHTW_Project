from PySide6.QtWidgets import QHBoxLayout, QWidget, QVBoxLayout, QListWidget, QLabel, QFrame, QStackedWidget

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap, QPainter, QColor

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
        self.create_ship_info_widgets()
        
        pass

    def create_layouts(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(15, 15, 15, 10)
        self.main_layout.setSpacing(12)

        self.ship_info_layout = QVBoxLayout()

        # Create Layouts
        self.create_header_layout()
        self.create_header_divider()
        self.create_ship_info_header_layout()
        self.create_ship_image_widgets()

        # Assemble Layouts
        self.main_layout.addLayout(self.header_layout)
        self.main_layout.addWidget(self.header_divider)
        self.main_layout.addLayout(self.ship_info_layout)
        self.main_layout.addWidget(self.ship_image)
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
        self.ship_info_layout = QHBoxLayout()

        # Left side
        self.ship_details_layout = QVBoxLayout()
        self.ship_details_layout.addWidget(self.ship_name_label)
        self.ship_details_layout.addWidget(self.ship_points_label)

        # Right side
        self.ship_info_layout.addLayout(self.ship_details_layout)
        self.ship_info_layout.addStretch()
        self.ship_info_layout.addWidget(self.ship_class_label)

    def create_ship_info_widgets (self):
        pass

    # Ship image
    def create_ship_image_widgets(self):
        self.ship_image = QLabel()
        self.ship_image.setObjectName("ship_image")

        self.ship_image.setAlignment(Qt.AlignLeft)

        pixmap = QPixmap("assets/images/SwordClass.png")

        self.ship_image.setPixmap(
            pixmap.scaled(
                600,
                350,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

    # Called by ShipDatabase (Parent)
    def set_ship(self, ship_id):

        if not ship_id:
            return

        ship = next(
            (ship for ship in self.ship_data["ships"]
            if ship["id"] == ship_id),
            None
        )

        if not ship:
            return

        self.ship_name_label.setText(ship["name"])
        self.ship_points_label.setText(f'{ship["points"]} POINTS')
        self.ship_class_label.setText(ship["class"])
    