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

    def __init__(self, ship_data):
        super().__init__()
        self.setObjectName("ship_list_panel")
        self.ship_data = ship_data
        self.selected_ship_class = None
        self.selected_ship_id = None

        self.init_ui()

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

        # If text changes, update ship filter
        self.search_bar.textChanged.connect(self.filter_ships)
 
    # Filter Buttons
    def create_filter_buttons_widgets(self):
        self.button_all = QPushButton("All")
        self.button_all.setObjectName("ship_list_button_all")
        self.button_all.setCheckable(True)
        self.button_all.setChecked(True)

        self.button_escort = QPushButton("Escort")
        self.button_escort.setObjectName("ship_list_button_escort")
        self.button_escort.setCheckable(True)

        self.button_cruiser = QPushButton("Cruiser")
        self.button_cruiser.setObjectName("ship_list_button_cruiser")
        self.button_cruiser.setCheckable(True)

        self.button_battleship = QPushButton("Battleship")
        self.button_battleship.setObjectName("ship_list_button_battleship")
        self.button_battleship.setCheckable(True)

        # Set ship class for the filtered list
        self.button_all.clicked.connect(
            lambda: self.set_ship_class(None)
        )

        self.button_escort.clicked.connect(
            lambda: self.set_ship_class("Escort")
        )

        self.button_cruiser.clicked.connect(
            lambda: self.set_ship_class("Cruiser")
        )

        self.button_battleship.clicked.connect(
            lambda: self.set_ship_class("Battleship")
        )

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

        self.ship_selection_group = QButtonGroup(self)
        self.ship_selection_group.setExclusive(False)
        self.create_ship_list_items()

        self.ship_list_container.setLayout(self.ship_list_scroll_layout)
        self.ship_scroll_area.setWidget(self.ship_list_container)

        self.ship_list_scroll_layout.addStretch()

    def create_ship_list_items(self, ships=None):

        if ships is None:
            ships = self.ship_data["ships"]

        for ship in ships:
            ship_item = ShipListItem(ship)

            self.ship_selection_group.addButton(ship_item)

            ship_item.clicked.connect(
                lambda checked=False, button=ship_item:
                self.handle_ship_selection(button)
            )

            self.ship_list_scroll_layout.addWidget(ship_item)
        
        self.ship_list_scroll_layout.addStretch()

    def handle_ship_selection(self, selected_button):
        for button in self.ship_selection_group.buttons():
            if button != selected_button:
                button.setChecked(False)

        if selected_button.isChecked():
            self.selected_ship_id = selected_button.ship["id"]
            self.ship_selected.emit(self.selected_ship_id)
        else:
            self.selected_ship_id = None
            self.ship_selected.emit("")

    def filter_ships(self, ship_class=None):
        search_text = self.search_bar.text().lower()
        filtered_ships = []

        for ship in self.ship_data["ships"]:
            
            # Check category filter
            if self.selected_ship_class is not None and ship["class"] != self.selected_ship_class:
                continue

            # Check search filter
            if search_text not in ship["name"].lower() and \
            search_text not in ship["class"].lower():
                continue

            filtered_ships.append(ship)

        # Deselect current ship
        if self.selected_ship_id:
            self.selected_ship_id = None
            self.ship_selected.emit("")

        # Clear existing list
        while self.ship_list_scroll_layout.count():
            item = self.ship_list_scroll_layout.takeAt(0)

            widget = item.widget()

            if widget:
                self.ship_selection_group.removeButton(widget)
                widget.deleteLater()

        # Populate with filtered list
        self.create_ship_list_items(filtered_ships)

    # for button filter management
    def set_ship_class(self, ship_class):
        self.selected_ship_class = ship_class
        self.filter_ships()
    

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
        self.icon_container.setFixedSize(50, 40)

        self.icon_layout = QGridLayout(self.icon_container)
        self.icon_layout.setContentsMargins(0, 0, 0, 0)

        self.main_icon = self.create_ship_image(40, self.ship["main_icon"], QColor("#FFFFFF"))
        self.sub_icon = self.create_ship_image(20, self.ship["sub_icon"], QColor(self.ship["sub_icon_color"]))

        self.icon_layout.addWidget(self.main_icon, 0, 0, Qt.AlignLeft)
        self.icon_layout.addWidget(self.sub_icon, 0, 0, Qt.AlignRight | Qt.AlignTop)

        # Ship information
        self.info_layout = QVBoxLayout()
        self.info_layout.setSpacing(2)

        self.ship_name = QLabel(self.ship["name"])
        self.ship_class = QLabel(self.ship["class"])

        self.info_layout.addWidget(self.ship_name)
        self.info_layout.addWidget(self.ship_class)

        # Assemble
        self.main_layout.addWidget(self.icon_container)
        self.main_layout.addLayout(self.info_layout)

    def create_ship_image(self, size, ship_image_path, colour: QColor):
        ship_icon = QLabel()
        ship_icon.setFixedSize(size, size)
        ship_icon.setAlignment(Qt.AlignCenter)

        pixmap = QPixmap(ship_image_path)

        painter = QPainter(pixmap)
        painter.setCompositionMode(QPainter.CompositionMode_SourceIn)
        painter.fillRect(pixmap.rect(), colour)
        painter.end()

        ship_icon.setPixmap(
            pixmap.scaled(
                size, size,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

        return ship_icon