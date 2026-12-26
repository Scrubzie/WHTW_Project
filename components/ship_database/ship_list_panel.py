
from PySide6.QtWidgets import (
    QButtonGroup,
    QHBoxLayout,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QWidget,
    QVBoxLayout,
    QLabel,
    QFrame,
    QSizePolicy
)

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap, QPainter, QColor

class ShipListPanel(QFrame):

    ship_selected = Signal(str)

    def __init__(self):
        super().__init__()
        self.setObjectName("ship_list_panel")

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

        self.ship_item_1 = ShipListItem("Sword")
        self.ship_item_2 = ShipListItem("Firestorm")
        self.ship_item_3 = ShipListItem("Sword")
        self.ship_item_4 = ShipListItem("Firestorm")
        self.ship_item_5 = ShipListItem("Sword")
        self.ship_item_6 = ShipListItem("Firestorm")
        self.ship_item_7 = ShipListItem("Sword")
        self.ship_item_8 = ShipListItem("Firestorm")

    def create_ship_list_layout(self):
        self.ship_scroll_area.setWidgetResizable(True)
        self.ship_scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.ship_scroll_area.setFrameShape(QFrame.NoFrame)

        self.ship_list_scroll_layout = QVBoxLayout()
        self.ship_list_scroll_layout.setSpacing(0)
        self.ship_list_scroll_layout.setContentsMargins(0, 0, 0, 0)

        self.ship_list_scroll_layout.addWidget(self.ship_item_1)
        self.ship_list_scroll_layout.addWidget(self.ship_item_2)
        self.ship_list_scroll_layout.addWidget(self.ship_item_3)
        self.ship_list_scroll_layout.addWidget(self.ship_item_4)
        self.ship_list_scroll_layout.addWidget(self.ship_item_5)
        self.ship_list_scroll_layout.addWidget(self.ship_item_6)
        self.ship_list_scroll_layout.addWidget(self.ship_item_7)
        self.ship_list_scroll_layout.addWidget(self.ship_item_8)

        self.ship_list_container.setLayout(self.ship_list_scroll_layout)
        self.ship_scroll_area.setWidget(self.ship_list_container)

        

        self.ship_list_scroll_layout.addStretch()

    def init_ui_old(self):

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)

        self.panel_background = QFrame()
        self.panel_background.setObjectName(
            "ship_list_panel_background"
        )

        self.panel_layout = QVBoxLayout(self.panel_background)

        # Titles
        self.title_container = QHBoxLayout()

        self.title_label = QLabel("Ship List")
        self.title_label.setObjectName("ship_list_title")
        self.title_label.setAlignment(
            Qt.AlignTop | Qt.AlignLeft
        )

        self.vessels_label = QLabel("Vessels")
        self.vessels_label.setObjectName(
            "ship_list_vessels_title"
        )
        self.vessels_label.setAlignment(
            Qt.AlignTop | Qt.AlignRight
        )

        self.title_container.addWidget(self.title_label)
        self.title_container.addWidget(self.vessels_label)

        # Search Bar
        self.search_bar = QLineEdit()
        self.search_bar.setObjectName("ship_list_search_bar")
        self.search_bar.setPlaceholderText("Search vessels...")

        # Filter Buttons
        self.buttons_container = QHBoxLayout()

        self.buttons_group = QButtonGroup(self)
        self.buttons_group.setExclusive(True)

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
        self.button_battleship.setObjectName(
            "ship_list_button_battleship"
        )
        self.button_battleship.setCheckable(True)

        self.filter_buttons = [
            self.button_all,
            self.button_escort,
            self.button_cruiser,
            self.button_battleship
        ]

        for button in self.filter_buttons:
            self.buttons_group.addButton(button)
            self.buttons_container.addWidget(button, 1)

        self.button_all.setChecked(True)

        # Add Header Components
        self.panel_layout.addLayout(self.title_container)
        self.panel_layout.addWidget(self.search_bar)
        self.panel_layout.addLayout(self.buttons_container)

        # Ship Scroll Area
        self.ship_scroll_area = QScrollArea()
        self.ship_scroll_area.setObjectName("ship_scroll_area")
        self.ship_scroll_area.setWidgetResizable(True)

        self.ship_scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff
        )

        self.ship_scroll_area.setFrameShape(QFrame.NoFrame)

        # Ship List Container
        self.ship_list_container = QWidget()

        self.ship_list_layout = QVBoxLayout(
            self.ship_list_container
        )

        self.ship_list_layout.setContentsMargins(0, 0, 0, 0)
        self.ship_list_layout.setSpacing(0)

        # Ship Selection Group
        self.ship_items_group = QButtonGroup(self)
        self.ship_items_group.setExclusive(True)

        # Ship Data
        ships = [
            (
                "imperial_escort_sword",
                "Sword-Class Frigate",
                "Escort",
                35
            ),
            (
                "imperial_escort_firestorm",
                "Firestorm Frigate",
                "Escort",
                35
            ),
            (
                "imperial_escort_cobra",
                "Cobra Destroyer",
                "Escort",
                30
            ),
            (
                "imperial_cruiser_lunar",
                "Lunar-Class Cruiser",
                "Cruiser",
                180
            ),
            (
                "imperial_cruiser_gothic",
                "Gothic-Class Cruiser",
                "Cruiser",
                180
            ),
            (
                "imperial_battleship_retribution",
                "Retribution Battleship",
                "Battleship",
                345
            )
        ]

        # Create Ship Items
        for ship_id, name, ship_class, points in ships:

            ship_item = ShipListItemOLD(
                ship_id,
                name,
                ship_class,
                points
            )

            self.ship_items_group.addButton(ship_item)

            ship_item.ship_selected.connect(
                self.ship_selected
            )

            self.ship_list_layout.addWidget(ship_item)

        # Push Remaining Space Below Ship Entries
        self.ship_list_layout.addStretch()

        # Select First Ship
        if self.ship_items_group.buttons():

            first_ship = self.ship_items_group.buttons()[0]
            first_ship.setChecked(True)
            first_ship.ship_selected.emit(first_ship.ship_id)

        # Finish Scroll Area
        self.ship_scroll_area.setWidget(
            self.ship_list_container
        )

        self.panel_layout.addWidget(
            self.ship_scroll_area,
            1
        )

        # Add Background
        self.main_layout.addWidget(self.panel_background)

class ShipListItem(QPushButton):
    def __init__(self, name):
        super().__init__()
        self.name = name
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

        # Image placeholder
        self.ship_image = QLabel()
        self.ship_image.setObjectName("ship_list_item_image")
        self.ship_image.setFixedSize(45, 40)
        self.ship_image.setAlignment(Qt.AlignCenter)
        pixmap = QPixmap("assets/images/spear_black.png")

        painter = QPainter(pixmap)
        painter.setCompositionMode(QPainter.CompositionMode_SourceIn)
        painter.fillRect(pixmap.rect(), QColor("#FFFFFF"))
        painter.end()
        
        self.ship_image.setPixmap(
            pixmap.scaled(
                40, 40,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

        # Ship information
        self.info_layout = QVBoxLayout()
        self.info_layout.setSpacing(2)

        self.ship_name = QLabel("Sword-Class Frigate")
        self.ship_class = QLabel("Escort")

        self.info_layout.addWidget(self.ship_name)
        self.info_layout.addWidget(self.ship_class)

        # Assemble
        self.main_layout.addWidget(self.ship_image)
        self.main_layout.addLayout(self.info_layout)

class ShipListItemOLD(QPushButton):

    ship_selected = Signal(str)

    def __init__(self, ship_id, name, ship_class, points):
        super().__init__()

        self.ship_id = ship_id

        self.setObjectName("ship_list_item")
        self.setCheckable(True)
        self.setCursor(Qt.PointingHandCursor)

        self.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        self.setFixedHeight(48)

        self.init_ui(name, ship_class, points)

        self.clicked.connect(self.emit_selection)

    def init_ui(self, name, ship_class, points):

        self.main_layout = QHBoxLayout(self)
        self.main_layout.setContentsMargins(6, 2, 6, 2)
        self.main_layout.setSpacing(8)

        # Ship image
        self.ship_image = QLabel("SHIP")
        self.ship_image.setObjectName("ship_list_item_image")
        self.ship_image.setFixedSize(45, 32)
        self.ship_image.setAlignment(Qt.AlignCenter)

        # Ship information
        self.info_layout = QVBoxLayout()
        self.info_layout.setSpacing(1)

        self.name_label = QLabel(name)
        self.name_label.setObjectName("ship_list_item_name")

        self.details_label = QLabel(
            f"{ship_class} – {points} pts"
        )
        self.details_label.setObjectName("ship_list_item_details")

        self.info_layout.addWidget(self.name_label)
        self.info_layout.addWidget(self.details_label)

        # Arrow
        self.arrow_label = QLabel("›")
        self.arrow_label.setObjectName("ship_list_item_arrow")

        self.main_layout.addWidget(self.ship_image)
        self.main_layout.addLayout(self.info_layout, 1)
        self.main_layout.addWidget(self.arrow_label)

    def emit_selection(self):
        self.ship_selected.emit(self.ship_id)