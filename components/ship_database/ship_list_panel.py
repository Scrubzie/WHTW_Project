import json
from PySide6.QtWidgets import (
    QButtonGroup,
    QGridLayout,
    QHBoxLayout,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QWidget,
    QVBoxLayout,
    QLabel,
    QFrame,
)

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap, QPainter, QColor

class ShipListPanel(QFrame):

    ship_selected = Signal(str)

    def __init__(self):
        super().__init__()
        self.setObjectName("ship_list_panel")

        self.init_data()
        self.init_ui()

    def init_data(self):
        with open("data/ships/imperial_ships.json", "r") as file:
            self.ship_data = json.load(file)

    # UI Initialisation

    def init_ui(self):

        self.create_widgets()
        self.create_layouts()

    def create_widgets(self):
        self.create_title_widgets()
        self.create_search_bar()
        self.create_filter_buttons_widgets()
        self.create_ship_list_widgets()

    def create_layouts(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(15, 15, 15, 10)

        # Create Layouts
        self.create_title_layout()
        self.create_filter_buttons_layout()
        self.create_ship_list_layout()

        # Assemble Layouts
        self.main_layout.addLayout(self.title_container)
        self.main_layout.addWidget(self.search_bar)
        self.main_layout.addLayout(self.buttons_container)
        self.main_layout.addWidget(self.ship_scroll_area, 1)
        self.main_layout.addStretch()

    # Title
    def create_title_widgets(self):

        self.title_label = QLabel("Ship List")
        self.title_label.setObjectName("ship_list_title")
        self.title_label.setAlignment(Qt.AlignTop | Qt.AlignLeft)

        self.vessels_label = QLabel("Vessels")
        self.vessels_label.setObjectName("ship_list_vessels_title")
        self.vessels_label.setAlignment(Qt.AlignTop | Qt.AlignRight)

    def create_title_layout(self):

        self.title_container = QHBoxLayout()

        self.title_container.addWidget(
            self.title_label
        )

        self.title_container.addWidget(
            self.vessels_label
        )

    # Search Bar
    def create_search_bar(self):
        self.search_bar = QLineEdit()
        self.search_bar.setObjectName("ship_list_search_bar")
        self.search_bar.setPlaceholderText("Search vessels...")       
 
    # Filter Buttons
    def create_filter_buttons_widgets(self):
        self.button_all = QPushButton("All")
        self.button_all.setObjectName("ship_list_button_all")
        self.button_all.setCheckable(True)

        self.button_escort = QPushButton("Escort")
        self.button_escort.setObjectName("ship_list_button_escort")
        self.button_escort.setCheckable(True)

        self.button_cruiser = QPushButton("Cruiser")
        self.button_cruiser.setObjectName("ship_list_button_cruiser")
        self.button_cruiser.setCheckable(True)

        self.button_battleship = QPushButton("Battleship")
        self.button_battleship.setObjectName("ship_list_button_battleship")
        self.button_battleship.setCheckable(True)

    def create_filter_buttons_layout(self):
        self.buttons_container = QHBoxLayout()

        self.buttons_group = QButtonGroup(self)
        self.buttons_group.setExclusive(True)
        
        self.filter_buttons = [
            self.button_all,
            self.button_escort,
            self.button_cruiser,
            self.button_battleship
        ]

        for button in self.filter_buttons:
            self.buttons_group.addButton(button)
            self.buttons_container.addWidget(button, 1)

    # Ship List
    def create_ship_list_widgets(self):
        self.ship_scroll_area = QScrollArea()
        self.ship_scroll_area.setObjectName("ship_scroll_area")

        self.ship_list_container = QWidget()
        self.ship_list_container.setObjectName("ship_list_container")

    def create_ship_list_layout(self):
        self.ship_scroll_area.setWidgetResizable(True)
        self.ship_scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.ship_scroll_area.setFrameShape(QFrame.NoFrame)

        self.ship_list_scroll_layout = QVBoxLayout()
        self.ship_list_scroll_layout.setSpacing(0)
        self.ship_list_scroll_layout.setContentsMargins(0, 0, 0, 0)

        self.create_ship_list_items()

        self.ship_list_container.setLayout(self.ship_list_scroll_layout)
        self.ship_scroll_area.setWidget(self.ship_list_container)

        self.ship_list_scroll_layout.addStretch()

    def create_ship_list_items(self):
        for ship in self.ship_data["ships"]:
            ship_item = ShipListItem(ship)
            self.ship_list_scroll_layout.addWidget(ship_item)
    

class ShipListItem(QPushButton):
    def __init__(self, ship):
        super().__init__()

        self.ship = ship

        self.setObjectName("ship_list_item")
        self.setCheckable(True)
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedHeight(55)

        self.init_ui()

    def init_ui(self):
        self.create_layout()

    def create_layout(self):
        # Main horizontal layout
        self.main_layout = QHBoxLayout(self)
        self.main_layout.setContentsMargins(8, 4, 8, 4)
        self.main_layout.setSpacing(10)

        # Icon container
        self.icon_container = QWidget()
        self.icon_container.setFixedSize(45, 40)

        self.icon_layout = QGridLayout(self.icon_container)
        self.icon_layout.setContentsMargins(0, 0, 0, 0)

        # Main icon
        self.main_icon = QLabel()
        self.main_icon.setFixedSize(40, 40)
        self.main_icon.setAlignment(Qt.AlignCenter)

        main_pixmap = QPixmap(self.ship["main_icon"])

        painter = QPainter(main_pixmap)
        painter.setCompositionMode(QPainter.CompositionMode_SourceIn)
        painter.fillRect(main_pixmap.rect(), QColor("#FFFFFF"))
        painter.end()

        self.main_icon.setPixmap(
            main_pixmap.scaled(
                40, 40,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

        # Secondary icon
        self.sub_icon = QLabel()
        self.sub_icon.setObjectName("ship_list_item_sub_icon")
        self.sub_icon.setFixedSize(12, 12)
        self.sub_icon.setAlignment(Qt.AlignCenter)

        sub_pixmap = QPixmap(self.ship["sub_icon"])

        painter = QPainter(sub_pixmap)
        painter.setCompositionMode(QPainter.CompositionMode_SourceIn)
        painter.fillRect(sub_pixmap.rect(), QColor("#C5A66A"))
        painter.end()

        self.sub_icon.setPixmap(
            sub_pixmap.scaled(
                12, 12,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

        # Overlay both icons
        self.icon_layout.addWidget(self.main_icon, 0, 0)
        self.icon_layout.addWidget(
            self.sub_icon, 0, 0,
            Qt.AlignRight | Qt.AlignTop
        )

        # Ship information
        self.info_layout = QVBoxLayout()
        self.info_layout.setSpacing(2)

        self.ship_name = QLabel(self.ship["name"])
        self.ship_class = QLabel(self.ship["class"])

        self.info_layout.addWidget(self.ship_name)
        self.info_layout.addWidget(self.ship_class)

        # Assemble
        #self.main_layout.addWidget(self.ship_image)
        self.main_layout.addWidget(self.icon_container)
        self.main_layout.addLayout(self.info_layout)