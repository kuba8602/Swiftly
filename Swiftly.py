import sys
import os
import json
import math
from datetime import datetime
from urllib.parse import quote_plus

from PyQt5.QtCore import (
    Qt, QUrl, QTimer, QRectF, QStandardPaths
)
from PyQt5.QtGui import (
    QColor, QPainter, QPen, QBrush, QFont, QLinearGradient,
    QKeySequence, QPixmap
)
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTabWidget, QComboBox, QCheckBox,
    QDialog, QListWidget, QListWidgetItem, QProgressBar, QFrame,
    QShortcut, QFileDialog, QMessageBox, QStackedWidget, QScrollArea
)
from PyQt5.QtWebEngineWidgets import (
    QWebEngineView, QWebEnginePage, QWebEngineProfile, QWebEngineDownloadItem
)


# ==============================================================================
# TŁUMACZENIA (PL, EN, DE, FR, CS, ES, IT)
# ==============================================================================
TRANSLATIONS = {
    "pl": {
        "app_name": "Swiftly",
        "splash_tagline": "Szybka, lekka i nowoczesna nawigacja",
        "search_placeholder": "Szukaj w sieci lub wpisz adres URL...",
        "address_placeholder": "Wpisz adres lub wyszukaj...",
        "new_tab": "Nowa karta",
        "menu_history": "Historia",
        "menu_downloads": "Pobrane pliki",
        "menu_settings": "Ustawienia",
        "menu_more": "Więcej",
        "more_screenshot": "Zrób zrzut ekranu strony",
        "more_clear_history": "Wyczyść historię przeglądania",
        "more_about": "O przeglądarce Swiftly",
        "settings_title": "Ustawienia Swiftly",
        "setting_search_engine": "Domyślna wyszukiwarka:",
        "setting_language": "Język interfejsu:",
        "setting_theme": "Motyw:",
        "setting_show_loader": "Pokazuj duże niebieskie kółko podczas ładowania strony",
        "setting_show_bookmarks": "Pokazuj szybkie skróty na karcie startowej",
        "setting_show_download_bar": "Zawsze pokazuj dolny pasek pobierania przy aktywnym/ostatnim pobraniu",
        "setting_block_popups": "Blokuj niechciane wyskakujące okienka",
        "save_settings": "Zapisz ustawienia",
        "wizard_title": "Witaj w Swiftly — Konfiguracja początkowa",
        "wizard_subtitle": "Dostosuj przeglądarkę przed pierwszym użyciem",
        "wizard_finish": "Rozpocznij przeglądanie",
        "theme_light": "Jasny",
        "theme_dark": "Ciemny",
        "fullscreen_banner": "Jesteś w trybie pełnoekranowym — naciśnij F11, aby wrócić do trybu okienkowego",
        "download_started": "Pobieranie:",
        "download_done": "Ukończono:",
        "open_folder": "Otwórz folder",
        "clear_done": "Historia została wyczyszczona.",
        "screenshot_saved": "Zapisano zrzut ekranu:",
    },
    "en": {
        "app_name": "Swiftly",
        "splash_tagline": "Fast, light, and effortless browsing",
        "search_placeholder": "Search the web or enter a URL...",
        "address_placeholder": "Enter address or search...",
        "new_tab": "New Tab",
        "menu_history": "History",
        "menu_downloads": "Downloads",
        "menu_settings": "Settings",
        "menu_more": "More",
        "more_screenshot": "Capture page screenshot",
        "more_clear_history": "Clear browsing history",
        "more_about": "About Swiftly",
        "settings_title": "Swiftly Settings",
        "setting_search_engine": "Default search engine:",
        "setting_language": "Interface language:",
        "setting_theme": "Theme:",
        "setting_show_loader": "Show large blue circle in center while page loads",
        "setting_show_bookmarks": "Show quick shortcuts on start tab",
        "setting_show_download_bar": "Keep bottom download bar visible",
        "setting_block_popups": "Block unwanted pop-up windows",
        "save_settings": "Save settings",
        "wizard_title": "Welcome to Swiftly — First-Time Setup",
        "wizard_subtitle": "Customize your browser before getting started",
        "wizard_finish": "Start browsing",
        "theme_light": "Light",
        "theme_dark": "Dark",
        "fullscreen_banner": "You are in full screen — press F11 to return to windowed mode",
        "download_started": "Downloading:",
        "download_done": "Completed:",
        "open_folder": "Open folder",
        "clear_done": "Browsing history cleared.",
        "screenshot_saved": "Screenshot saved:",
    },
    "de": {
        "app_name": "Swiftly",
        "splash_tagline": "Schnelles und leichtes Surfen",
        "search_placeholder": "Im Web suchen oder URL eingeben...",
        "address_placeholder": "Adresse eingeben oder suchen...",
        "new_tab": "Neuer Tab",
        "menu_history": "Verlauf",
        "menu_downloads": "Downloads",
        "menu_settings": "Einstellungen",
        "menu_more": "Mehr",
        "more_screenshot": "Screenshot der Seite erstellen",
        "more_clear_history": "Verlauf löschen",
        "more_about": "Über Swiftly",
        "settings_title": "Swiftly Einstellungen",
        "setting_search_engine": "Standardsuchmaschine:",
        "setting_language": "Sprache:",
        "setting_theme": "Design:",
        "setting_show_loader": "Großen blauen Kreis beim Laden in der Mitte anzeigen",
        "setting_show_bookmarks": "Schnellzugriffe auf dem Start-Tab anzeigen",
        "setting_show_download_bar": "Untere Download-Leiste anzeigen",
        "setting_block_popups": "Unerwünschte Pop-ups blockieren",
        "save_settings": "Einstellungen speichern",
        "wizard_title": "Willkommen bei Swiftly — Ersteinrichtung",
        "wizard_subtitle": "Passen Sie den Browser vor dem Start an",
        "wizard_finish": "Surfen starten",
        "theme_light": "Hell",
        "theme_dark": "Dunkel",
        "fullscreen_banner": "Vollbildmodus aktiv — drücken Sie F11, um zum Fenstermodus zurückzukehren",
        "download_started": "Lädt herunter:",
        "download_done": "Abgeschlossen:",
        "open_folder": "Ordner öffnen",
        "clear_done": "Verlauf wurde gelöscht.",
        "screenshot_saved": "Screenshot gespeichert:",
    },
    "fr": {
        "app_name": "Swiftly",
        "splash_tagline": "Navigation rapide et fluide",
        "search_placeholder": "Rechercher sur le web ou saisir une URL...",
        "address_placeholder": "Saisir une adresse ou rechercher...",
        "new_tab": "Nouvel onglet",
        "menu_history": "Historique",
        "menu_downloads": "Téléchargements",
        "menu_settings": "Paramètres",
        "menu_more": "Plus",
        "more_screenshot": "Capturer la page",
        "more_clear_history": "Effacer l'historique",
        "more_about": "À propos de Swiftly",
        "settings_title": "Paramètres de Swiftly",
        "setting_search_engine": "Moteur de recherche par défaut :",
        "setting_language": "Langue :",
        "setting_theme": "Thème :",
        "setting_show_loader": "Afficher un grand cercle bleu au centre pendant le chargement",
        "setting_show_bookmarks": "Afficher les raccourcis sur l'onglet d'accueil",
        "setting_show_download_bar": "Afficher la barre de téléchargement en bas",
        "setting_block_popups": "Bloquer les fenêtres contextuelles indésirables",
        "save_settings": "Enregistrer",
        "wizard_title": "Bienvenue dans Swiftly — Configuration initiale",
        "wizard_subtitle": "Personnalisez votre navigateur avant de commencer",
        "wizard_finish": "Commencer",
        "theme_light": "Clair",
        "theme_dark": "Sombre",
        "fullscreen_banner": "Mode plein écran actif — appuyez sur F11 pour revenir au mode fenêtre",
        "download_started": "Téléchargement :",
        "download_done": "Terminé :",
        "open_folder": "Ouvrir le dossier",
        "clear_done": "Historique effacé.",
        "screenshot_saved": "Capture enregistrée :",
    },
    "cs": {
        "app_name": "Swiftly",
        "splash_tagline": "Rychlé a lehké prohlížení",
        "search_placeholder": "Hledat na webu nebo zadat URL...",
        "address_placeholder": "Zadejte adresu nebo hledejte...",
        "new_tab": "Nová karta",
        "menu_history": "Historie",
        "menu_downloads": "Stahování",
        "menu_settings": "Nastavení",
        "menu_more": "Více",
        "more_screenshot": "Pořídit snímek stránky",
        "more_clear_history": "Vymazat historii",
        "more_about": "O prohlížeči Swiftly",
        "settings_title": "Nastavení Swiftly",
        "setting_search_engine": "Výchozí vyhledávač:",
        "setting_language": "Jazyk:",
        "setting_theme": "Motiv:",
        "setting_show_loader": "Zobrazovat velký modrý kruh uprostřed při načítání",
        "setting_show_bookmarks": "Zobrazit rychlé odkazy na úvodní kartě",
        "setting_show_download_bar": "Zobrazovat spodní lištu stahování",
        "setting_block_popups": "Blokovat vyskakovací okna",
        "save_settings": "Uložit nastavení",
        "wizard_title": "Vítejte v Swiftly — První nastavení",
        "wizard_subtitle": "Přizpůsobte si prohlížeč před prvním použitím",
        "wizard_finish": "Začít prohlížet",
        "theme_light": "Světlý",
        "theme_dark": "Tmavý",
        "fullscreen_banner": "Jste v režimu celé obrazovky — stisknutím F11 se vrátíte do okna",
        "download_started": "Stahuje se:",
        "download_done": "Dokončeno:",
        "open_folder": "Otevřít složku",
        "clear_done": "Historie byla vymazána.",
        "screenshot_saved": "Snímek uložen:",
    },
    "es": {
        "app_name": "Swiftly",
        "splash_tagline": "Navegación rápida y ligera",
        "search_placeholder": "Buscar en la web o escribir una URL...",
        "address_placeholder": "Escribe una dirección o busca...",
        "new_tab": "Nueva pestaña",
        "menu_history": "Historial",
        "menu_downloads": "Descargas",
        "menu_settings": "Configuración",
        "menu_more": "Más",
        "more_screenshot": "Capturar pantalla de la página",
        "more_clear_history": "Borrar historial",
        "more_about": "Acerca de Swiftly",
        "settings_title": "Configuración de Swiftly",
        "setting_search_engine": "Motor de búsqueda predeterminado:",
        "setting_language": "Idioma:",
        "setting_theme": "Tema:",
        "setting_show_loader": "Mostrar un círculo azul grande en el centro al cargar",
        "setting_show_bookmarks": "Mostrar accesos rápidos en la pestaña de inicio",
        "setting_show_download_bar": "Mostrar barra de descargas inferior",
        "setting_block_popups": "Bloquear ventanas emergentes",
        "save_settings": "Guardar configuración",
        "wizard_title": "Bienvenido a Swiftly — Configuración inicial",
        "wizard_subtitle": "Personaliza tu navegador antes de empezar",
        "wizard_finish": "Empezar a navegar",
        "theme_light": "Claro",
        "theme_dark": "Oscuro",
        "fullscreen_banner": "Estás en pantalla completa — presiona F11 para volver al modo ventana",
        "download_started": "Descargando:",
        "download_done": "Completado:",
        "open_folder": "Abrir carpeta",
        "clear_done": "Historial borrado.",
        "screenshot_saved": "Captura guardada:",
    },
    "it": {
        "app_name": "Swiftly",
        "splash_tagline": "Navigazione rapida e leggera",
        "search_placeholder": "Cerca sul web o inserisci un URL...",
        "address_placeholder": "Inserisci indirizzo o cerca...",
        "new_tab": "Nuova scheda",
        "menu_history": "Cronologia",
        "menu_downloads": "Download",
        "menu_settings": "Impostazioni",
        "menu_more": "Altro",
        "more_screenshot": "Cattura schermata della pagina",
        "more_clear_history": "Cancella cronologia",
        "more_about": "Informazioni su Swiftly",
        "settings_title": "Impostazioni Swiftly",
        "setting_search_engine": "Motore di ricerca predefinito:",
        "setting_language": "Lingua:",
        "setting_theme": "Tema:",
        "setting_show_loader": "Mostra un grande cerchio blu al centro durante il caricamento",
        "setting_show_bookmarks": "Mostra collegamenti rapidi nella scheda iniziale",
        "setting_show_download_bar": "Mostra barra download in basso",
        "setting_block_popups": "Blocca finestre popup indesiderate",
        "save_settings": "Salva impostazioni",
        "wizard_title": "Benvenuto in Swiftly — Configurazione iniziale",
        "wizard_subtitle": "Personalizza il browser prima di iniziare",
        "wizard_finish": "Inizia a navigare",
        "theme_light": "Chiaro",
        "theme_dark": "Scuro",
        "fullscreen_banner": "Sei a schermo intero — premi F11 per tornare alla modalità finestra",
        "download_started": "Download in corso:",
        "download_done": "Completato:",
        "open_folder": "Apri cartella",
        "clear_done": "Cronologia cancellata.",
        "screenshot_saved": "Screenshot salvato:",
    },
}

LANGUAGES = [
    ("pl", "Polski"),
    ("en", "English"),
    ("de", "Deutsch"),
    ("fr", "Français"),
    ("cs", "Čeština"),
    ("es", "Español"),
    ("it", "Italiano"),
]

SEARCH_ENGINES = {
    "Google": "https://www.google.com/search?q={}",
    "DuckDuckGo": "https://duckduckgo.com/?q={}",
    "Bing": "https://www.bing.com/search?q={}",
    "Yahoo": "https://search.yahoo.com/search?p={}",
    "Ecosia": "https://www.ecosia.org/search?q={}",
}


# ==============================================================================
# ZARZĄDZANIE KONFIGURACJĄ, HISTORIĄ I POBIERANIEM
# ==============================================================================
class StorageManager:
    def __init__(self):
        base_dir = os.path.join(
            QStandardPaths.writableLocation(QStandardPaths.AppDataLocation),
            "SwiftlyBrowser"
        )
        os.makedirs(base_dir, exist_ok=True)
        self.config_path = os.path.join(base_dir, "config.json")
        self.history_path = os.path.join(base_dir, "history.json")
        self.downloads_path = os.path.join(base_dir, "downloads.json")

        self.default_config = {
            "first_run_done": False,
            "search_engine": "Google",
            "language": "pl",
            "theme": "light",
            "show_center_loader": True,
            "show_shortcuts": True,
            "show_download_bar": True,
            "block_popups": True,
        }
        self.config = self._load_json(self.config_path, self.default_config)
        for k, v in self.default_config.items():
            if k not in self.config:
                self.config[k] = v

        self.history = self._load_json(self.history_path, [])
        self.downloads = self._load_json(self.downloads_path, [])

    def _load_json(self, path, fallback):
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return fallback
        return fallback

    def _save_json(self, path, data):
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    def save_config(self):
        self._save_json(self.config_path, self.config)

    def add_history(self, title, url):
        if not url or url.startswith("about:") or url.startswith("swiftly://"):
            return
        entry = {
            "title": title or url,
            "url": url,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.history.insert(0, entry)
        self.history = self.history[:300]
        self._save_json(self.history_path, self.history)

    def clear_history(self):
        self.history = []
        self._save_json(self.history_path, self.history)

    def add_download_record(self, filename, path, status="completed"):
        entry = {
            "filename": filename,
            "path": path,
            "status": status,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.downloads.insert(0, entry)
        self.downloads = self.downloads[:200]
        self._save_json(self.downloads_path, self.downloads)


# ==============================================================================
# PEŁNOEKRANOWY SPLASH SCREEN Z MOTYWEM "SWIFTLY"
# ==============================================================================
class SwiftlySplashScreen(QWidget):
    def __init__(self, tagline="Szybka, lekka i nowoczesna nawigacja", on_finished=None):
        super().__init__(None, Qt.Window | Qt.FramelessWindowHint)
        self.tagline = tagline
        self.on_finished = on_finished
        self.angle = 0.0
        self.dash_offset = 0.0
        self.progress = 0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self._tick)
        self.timer.start(20)

        self.step_timer = QTimer(self)
        self.step_timer.timeout.connect(self._advance_progress)
        self.step_timer.start(35)

    def _tick(self):
        self.angle = (self.angle + 4.0) % 360.0
        self.dash_offset = (self.dash_offset + 6.0) % 120.0
        self.update()

    def _advance_progress(self):
        self.progress += 2
        if self.progress >= 100:
            self.progress = 100
            self.timer.stop()
            self.step_timer.stop()
            self.close()
            if callable(self.on_finished):
                self.on_finished()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        w, h = self.width(), self.height()
        bg_grad = QLinearGradient(0, 0, w, h)
        bg_grad.setColorAt(0.0, QColor("#071329"))
        bg_grad.setColorAt(0.5, QColor("#0c244d"))
        bg_grad.setColorAt(1.0, QColor("#091936"))
        painter.fillRect(0, 0, w, h, bg_grad)

        # Dynamiczne linie prędkości pasujące do nazwy "Swiftly"
        cx, cy = w / 2.0, h / 2.0
        for i in range(9):
            y_pos = cy - 150 + i * 38
            alpha = 35 if i % 2 == 0 else 65
            pen = QPen(QColor(56, 189, 248, alpha), 2.0)
            painter.setPen(pen)
            length = 140 + (i * 25) % 160
            x_start = ((self.dash_offset * (1.2 + i * 0.15) + i * 190) % (w + length)) - length
            painter.drawLine(int(x_start), int(y_pos), int(x_start + length), int(y_pos))

        # Obrotowy pierścień prędkości wokół logo
        ring_radius = 78
        ring_rect = QRectF(cx - ring_radius, cy - 115 - ring_radius, ring_radius * 2, ring_radius * 2)
        painter.setPen(QPen(QColor(30, 64, 175, 110), 6))
        painter.drawEllipse(ring_rect)

        arc_pen = QPen(QColor("#38bdf8"), 6)
        arc_pen.setCapStyle(Qt.RoundCap)
        painter.setPen(arc_pen)
        painter.drawArc(ring_rect, int(-self.angle * 16), int(120 * 16))

        # Strzała / symbol Swiftly w środku pierścienia
        painter.setBrush(QBrush(QColor("#38bdf8")))
        painter.setPen(Qt.NoPen)
        arrow_y = cy - 115
        points = [
            (cx - 24, arrow_y - 16),
            (cx + 28, arrow_y),
            (cx - 24, arrow_y + 16),
            (cx - 10, arrow_y),
        ]
        from PyQt5.QtGui import QPolygonF
        from PyQt5.QtCore import QPointF
        painter.drawPolygon(QPolygonF([QPointF(px, py) for px, py in points]))

        # Nazwa SWIFTLY
        painter.setPen(QColor("#ffffff"))
        title_font = QFont("Segoe UI", 48, QFont.Bold)
        painter.setFont(title_font)
        painter.drawText(QRectF(0, cy - 10, w, 72), Qt.AlignCenter, "Swiftly")

        # Podpis
        painter.setPen(QColor("#93c5fd"))
        sub_font = QFont("Segoe UI", 15)
        painter.setFont(sub_font)
        painter.drawText(QRectF(0, cy + 62, w, 34), Qt.AlignCenter, self.tagline)

        # Pasek postępu uruchamiania na dole
        bar_w = min(460, int(w * 0.4))
        bar_h = 8
        bar_x = (w - bar_w) / 2.0
        bar_y = cy + 125
        painter.setBrush(QBrush(QColor(15, 23, 42, 200)))
        painter.setPen(QPen(QColor(56, 189, 248, 90), 1))
        painter.drawRoundedRect(QRectF(bar_x, bar_y, bar_w, bar_h), 4, 4)

        fill_w = bar_w * (self.progress / 100.0)
        painter.setBrush(QBrush(QColor("#2563eb")))
        painter.setPen(Qt.NoPen)
        painter.drawRoundedRect(QRectF(bar_x, bar_y, fill_w, bar_h), 4, 4)

        painter.setPen(QColor("#cbd5e1"))
        pct_font = QFont("Segoe UI", 11)
        painter.setFont(pct_font)
        painter.drawText(QRectF(0, bar_y + 16, w, 24), Qt.AlignCenter, f"{self.progress}%")


# ==============================================================================
# DUŻE NIEBIESKIE KÓŁKO NA ŚRODKU STRONY PODCZAS ŁADOWANIA
# ==============================================================================
class CenterBlueLoaderOverlay(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_TransparentForMouseEvents, True)
        self.setAttribute(Qt.WA_NoSystemBackground, True)
        self.angle = 0.0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._spin)
        self.hide()

    def start_loading(self):
        self.raise_()
        self.show()
        if not self.timer.isActive():
            self.timer.start(16)

    def stop_loading(self):
        self.timer.stop()
        self.hide()

    def _spin(self):
        self.angle = (self.angle + 8.0) % 360.0
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        cx, cy = self.width() / 2.0, self.height() / 2.0
        radius = 58.0  # Duże niebieskie kółko na środku strony

        # Delikatne niebieskie tło kółka
        painter.setBrush(QBrush(QColor(37, 99, 235, 35)))
        painter.setPen(QPen(QColor(37, 99, 235, 70), 8))
        painter.drawEllipse(QRectF(cx - radius, cy - radius, radius * 2, radius * 2))

        # Obrotowy łuk dużego niebieskiego kółka
        pen = QPen(QColor("#1d4ed8"), 10)
        pen.setCapStyle(Qt.RoundCap)
        painter.setPen(pen)
        painter.drawArc(
            QRectF(cx - radius, cy - radius, radius * 2, radius * 2),
            int(-self.angle * 16),
            int(140 * 16)
        )


# ==============================================================================
# WŁASNA KARTA STARTOWA (SWIFTLY NA GÓRZE + WYSZUKIWARKA POD SPODEM)
# ==============================================================================
class SwiftlyStartTab(QWidget):
    def __init__(self, storage, on_navigate_callback, parent=None):
        super().__init__(parent)
        self.storage = storage
        self.on_navigate_callback = on_navigate_callback
        self._build_ui()
        self.apply_theme_and_lang()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setAlignment(Qt.AlignCenter)
        root.setContentsMargins(30, 30, 30, 30)

        card = QFrame(self)
        card.setObjectName("StartCard")
        card.setMaximumWidth(720)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(36, 36, 36, 36)
        card_layout.setSpacing(18)

        # Nazwa Swiftly na górze karty startowej
        self.title_label = QLabel("Swiftly")
        self.title_label.setObjectName("StartTitle")
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setFont(QFont("Segoe UI", 42, QFont.Bold))
        card_layout.addWidget(self.title_label)

        # Wyszukiwarka pod nazwą Swiftly
        search_row = QHBoxLayout()
        search_row.setSpacing(10)

        self.search_input = QLineEdit()
        self.search_input.setObjectName("StartSearchInput")
        self.search_input.setMinimumHeight(46)
        self.search_input.setFont(QFont("Segoe UI", 13))
        self.search_input.returnPressed.connect(self._trigger_search)
        search_row.addWidget(self.search_input)

        self.search_btn = QPushButton("🔍")
        self.search_btn.setObjectName("StartSearchBtn")
        self.search_btn.setMinimumSize(54, 46)
        self.search_btn.setCursor(Qt.PointingHandCursor)
        self.search_btn.clicked.connect(self._trigger_search)
        search_row.addWidget(self.search_btn)

        card_layout.addLayout(search_row)

        self.engine_hint = QLabel()
        self.engine_hint.setObjectName("EngineHint")
        self.engine_hint.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(self.engine_hint)

        # Szybkie skróty (opcjonalne w ustawieniach)
        self.shortcuts_widget = QWidget()
        shortcuts_layout = QHBoxLayout(self.shortcuts_widget)
        shortcuts_layout.setSpacing(10)
        shortcuts_layout.setContentsMargins(0, 8, 0, 0)

        quick_sites = [
            ("Google", "https://www.google.com"),
            ("Wikipedia", "https://www.wikipedia.org"),
            ("YouTube", "https://www.youtube.com"),
            ("GitHub", "https://github.com"),
        ]
        for label, url in quick_sites:
            btn = QPushButton(label)
            btn.setObjectName("ShortcutBtn")
            btn.setMinimumHeight(36)
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda _, u=url: self.on_navigate_callback(u))
            shortcuts_layout.addWidget(btn)

        card_layout.addWidget(self.shortcuts_widget)
        root.addWidget(card)

    def _trigger_search(self):
        text = self.search_input.text().strip()
        if text:
            self.on_navigate_callback(text)

    def apply_theme_and_lang(self):
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])
        engine_name = self.storage.config.get("search_engine", "Google")
        dark = self.storage.config.get("theme", "light") == "dark"

        self.title_label.setText(t["app_name"])
        self.search_input.setPlaceholderText(t["search_placeholder"])
        self.engine_hint.setText(f"{engine_name}")
        self.shortcuts_widget.setVisible(self.storage.config.get("show_shortcuts", True))

        if dark:
            self.setStyleSheet("""
                QWidget { background-color: #0b1220; color: #f1f5f9; }
                QFrame#StartCard {
                    background-color: #111c33;
                    border: 1px solid #1e293b;
                    border-radius: 16px;
                }
                QLabel#StartTitle { color: #38bdf8; }
                QLineEdit#StartSearchInput {
                    background-color: #0f172a;
                    color: #f8fafc;
                    border: 2px solid #2563eb;
                    border-radius: 10px;
                    padding: 0 14px;
                }
                QPushButton#StartSearchBtn {
                    background-color: #2563eb;
                    color: white;
                    border: none;
                    border-radius: 10px;
                    font-size: 16px;
                }
                QPushButton#StartSearchBtn:hover { background-color: #1d4ed8; }
                QLabel#EngineHint { color: #94a3b8; font-size: 12px; }
                QPushButton#ShortcutBtn {
                    background-color: #1e293b;
                    color: #e2e8f0;
                    border: 1px solid #334155;
                    border-radius: 8px;
                    padding: 6px 12px;
                }
                QPushButton#ShortcutBtn:hover { background-color: #2563eb; color: white; }
            """)
        else:
            self.setStyleSheet("""
                QWidget { background-color: #eff6ff; color: #0f172a; }
                QFrame#StartCard {
                    background-color: #ffffff;
                    border: 1px solid #dbeafe;
                    border-radius: 16px;
                }
                QLabel#StartTitle { color: #1d4ed8; }
                QLineEdit#StartSearchInput {
                    background-color: #f8fafc;
                    color: #0f172a;
                    border: 2px solid #3b82f6;
                    border-radius: 10px;
                    padding: 0 14px;
                }
                QPushButton#StartSearchBtn {
                    background-color: #2563eb;
                    color: white;
                    border: none;
                    border-radius: 10px;
                    font-size: 16px;
                }
                QPushButton#StartSearchBtn:hover { background-color: #1d4ed8; }
                QLabel#EngineHint { color: #64748b; font-size: 12px; }
                QPushButton#ShortcutBtn {
                    background-color: #f1f5f9;
                    color: #1e293b;
                    border: 1px solid #cbd5e1;
                    border-radius: 8px;
                    padding: 6px 12px;
                }
                QPushButton#ShortcutBtn:hover { background-color: #2563eb; color: white; }
            """)


# ==============================================================================
# WIDOK POJEDYNCZEJ KARTY (KARTA STARTOWA LUB STRONA WWW + KÓŁKO ŁADOWANIA)
# ==============================================================================
class BrowserTabPage(QWidget):
    def __init__(self, storage, main_window, parent=None):
        super().__init__(parent)
        self.storage = storage
        self.main_window = main_window
        self.is_start_tab = True

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.stack = QStackedWidget(self)
        layout.addWidget(self.stack)

        self.start_tab = SwiftlyStartTab(self.storage, self.navigate_to, self)
        self.stack.addWidget(self.start_tab)

        self.web_container = QWidget(self)
        web_layout = QVBoxLayout(self.web_container)
        web_layout.setContentsMargins(0, 0, 0, 0)
        web_layout.setSpacing(0)

        self.web_view = QWebEngineView(self.web_container)
        web_layout.addWidget(self.web_view)

        self.loader_overlay = CenterBlueLoaderOverlay(self.web_container)
        self.stack.addWidget(self.web_container)

        # Podpięcie sygnałów ładowania
        self.web_view.loadStarted.connect(self._on_load_started)
        self.web_view.loadFinished.connect(self._on_load_finished)
        self.web_view.urlChanged.connect(self._on_url_changed)
        self.web_view.titleChanged.connect(self._on_title_changed)

        self.show_start_tab()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.loader_overlay.resize(self.web_container.size())

    def show_start_tab(self):
        self.is_start_tab = True
        self.loader_overlay.stop_loading()
        self.stack.setCurrentWidget(self.start_tab)
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])
        self.main_window.update_tab_title(self, t["new_tab"])
        if self.main_window.current_tab() is self:
            self.main_window.address_bar.setText("")

    def navigate_to(self, raw_input):
        query = raw_input.strip()
        if not query:
            self.show_start_tab()
            return

        if query.lower() in ("swiftly://home", "about:blank"):
            self.show_start_tab()
            return

        # Sprawdź czy to adres URL czy fraza wyszukiwania
        if "." in query and " " not in query:
            if not query.startswith(("http://", "https://", "file://")):
                url_str = "https://" + query
            else:
                url_str = query
        elif query.startswith(("http://", "https://", "file://", "localhost")):
            if not query.startswith(("http://", "https://", "file://")):
                url_str = "http://" + query
            else:
                url_str = query
        else:
            engine_name = self.storage.config.get("search_engine", "Google")
            template = SEARCH_ENGINES.get(engine_name, SEARCH_ENGINES["Google"])
            url_str = template.format(quote_plus(query))

        self.is_start_tab = False
        self.stack.setCurrentWidget(self.web_container)
        self.loader_overlay.resize(self.web_container.size())
        self.web_view.setUrl(QUrl(url_str))

    def _on_load_started(self):
        if not self.is_start_tab and self.storage.config.get("show_center_loader", True):
            self.loader_overlay.resize(self.web_container.size())
            self.loader_overlay.start_loading()

    def _on_load_finished(self, ok):
        self.loader_overlay.stop_loading()
        url = self.web_view.url().toString()
        title = self.web_view.title() or url
        if not self.is_start_tab and url:
            self.storage.add_history(title, url)

    def _on_url_changed(self, qurl):
        if self.is_start_tab:
            return
        url_str = qurl.toString()
        if self.main_window.current_tab() is self:
            self.main_window.address_bar.setText(url_str)

    def _on_title_changed(self, title):
        if not self.is_start_tab:
            self.main_window.update_tab_title(self, title or self.web_view.url().toString())

    def refresh_settings(self):
        self.start_tab.apply_theme_and_lang()
        if not self.storage.config.get("show_center_loader", True):
            self.loader_overlay.stop_loading()
        if self.is_start_tab:
            lang = self.storage.config.get("language", "pl")
            t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])
            self.main_window.update_tab_title(self, t["new_tab"])


# ==============================================================================
# OKNO USTAWIEŃ / KREATOR PIERWSZEGO URUCHOMIENIA / HISTORIA / POBRANE
# ==============================================================================
class SettingsDialog(QDialog):
    def __init__(self, storage, is_first_run=False, parent=None):
        super().__init__(parent)
        self.storage = storage
        self.is_first_run = is_first_run
        self.setMinimumWidth(500)
        self._build_ui()
        self._apply_theme()

    def _build_ui(self):
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])

        self.setWindowTitle(t["wizard_title"] if self.is_first_run else t["settings_title"])

        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(24, 24, 24, 24)

        heading = QLabel(t["wizard_title"] if self.is_first_run else t["settings_title"])
        heading.setFont(QFont("Segoe UI", 16, QFont.Bold))
        layout.addWidget(heading)

        if self.is_first_run:
            sub = QLabel(t["wizard_subtitle"])
            layout.addWidget(sub)

        # Wyszukiwarka
        layout.addWidget(QLabel(t["setting_search_engine"]))
        self.engine_combo = QComboBox()
        for name in SEARCH_ENGINES.keys():
            self.engine_combo.addItem(name)
        cur_engine = self.storage.config.get("search_engine", "Google")
        idx = self.engine_combo.findText(cur_engine)
        if idx >= 0:
            self.engine_combo.setCurrentIndex(idx)
        layout.addWidget(self.engine_combo)

        # Język
        layout.addWidget(QLabel(t["setting_language"]))
        self.lang_combo = QComboBox()
        for code, label in LANGUAGES:
            self.lang_combo.addItem(label, code)
        for i in range(self.lang_combo.count()):
            if self.lang_combo.itemData(i) == lang:
                self.lang_combo.setCurrentIndex(i)
                break
        layout.addWidget(self.lang_combo)

        # Motyw
        layout.addWidget(QLabel(t["setting_theme"]))
        self.theme_combo = QComboBox()
        self.theme_combo.addItem(t["theme_light"], "light")
        self.theme_combo.addItem(t["theme_dark"], "dark")
        if self.storage.config.get("theme", "light") == "dark":
            self.theme_combo.setCurrentIndex(1)
        layout.addWidget(self.theme_combo)

        # Opcje widoczności elementów
        self.loader_cb = QCheckBox(t["setting_show_loader"])
        self.loader_cb.setChecked(self.storage.config.get("show_center_loader", True))
        layout.addWidget(self.loader_cb)

        self.shortcuts_cb = QCheckBox(t["setting_show_shortcuts"])
        self.shortcuts_cb.setChecked(self.storage.config.get("show_shortcuts", True))
        layout.addWidget(self.shortcuts_cb)

        self.dl_bar_cb = QCheckBox(t["setting_show_download_bar"])
        self.dl_bar_cb.setChecked(self.storage.config.get("show_download_bar", True))
        layout.addWidget(self.dl_bar_cb)

        self.popup_cb = QCheckBox(t["setting_block_popups"])
        self.popup_cb.setChecked(self.storage.config.get("block_popups", True))
        layout.addWidget(self.popup_cb)

        save_btn = QPushButton(t["wizard_finish"] if self.is_first_run else t["save_settings"])
        save_btn.setMinimumHeight(38)
        save_btn.setCursor(Qt.PointingHandCursor)
        save_btn.clicked.connect(self._save)
        layout.addWidget(save_btn)

    def _apply_theme(self):
        dark = self.storage.config.get("theme", "light") == "dark"
        if dark:
            self.setStyleSheet("""
                QDialog { background-color: #0f172a; color: #f1f5f9; }
                QComboBox, QCheckBox { color: #f1f5f9; padding: 4px; }
                QPushButton {
                    background-color: #2563eb; color: white; border: none; border-radius: 6px; font-weight: bold;
                }
                QPushButton:hover { background-color: #1d4ed8; }
            """)
        else:
            self.setStyleSheet("""
                QDialog { background-color: #ffffff; color: #0f172a; }
                QComboBox, QCheckBox { color: #0f172a; padding: 4px; }
                QPushButton {
                    background-color: #2563eb; color: white; border: none; border-radius: 6px; font-weight: bold;
                }
                QPushButton:hover { background-color: #1d4ed8; }
            """)

    def _save(self):
        self.storage.config["search_engine"] = self.engine_combo.currentText()
        self.storage.config["language"] = self.lang_combo.currentData()
        self.storage.config["theme"] = self.theme_combo.currentData()
        self.storage.config["show_center_loader"] = self.loader_cb.isChecked()
        self.storage.config["show_shortcuts"] = self.shortcuts_cb.isChecked()
        self.storage.config["show_download_bar"] = self.dl_bar_cb.isChecked()
        self.storage.config["block_popups"] = self.popup_cb.isChecked()
        if self.is_first_run:
            self.storage.config["first_run_done"] = True
        self.storage.save_config()
        self.accept()


class HistoryDialog(QDialog):
    def __init__(self, storage, on_open_url, parent=None):
        super().__init__(parent)
        self.storage = storage
        self.on_open_url = on_open_url
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])
        self.setWindowTitle(t["menu_history"])
        self.resize(620, 420)

        layout = QVBoxLayout(self)
        self.list_widget = QListWidget()
        for item in self.storage.history:
            lw_item = QListWidgetItem(f"[{item.get('time', '')}]  {item.get('title', '')}  —  {item.get('url', '')}")
            lw_item.setData(Qt.UserRole, item.get("url", ""))
            self.list_widget.addItem(lw_item)
        self.list_widget.itemDoubleClicked.connect(self._open_selected)
        layout.addWidget(self.list_widget)

    def _open_selected(self, item):
        url = item.data(Qt.UserRole)
        if url:
            self.on_open_url(url)
            self.accept()


class DownloadsDialog(QDialog):
    def __init__(self, storage, parent=None):
        super().__init__(parent)
        self.storage = storage
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])
        self.setWindowTitle(t["menu_downloads"])
        self.resize(620, 400)

        layout = QVBoxLayout(self)
        list_widget = QListWidget()
        for item in self.storage.downloads:
            line = f"[{item.get('time', '')}]  {item.get('filename', '')}  ({item.get('status', '')}) -> {item.get('path', '')}"
            list_widget.addItem(QListWidgetItem(line))
        layout.addWidget(list_widget)


# ==============================================================================
# GŁÓWNE OKNO PRZEGLĄDARKI SWIFTLY
# ==============================================================================
class SwiftlyMainWindow(QMainWindow):
    def __init__(self, storage):
        super().__init__()
        self.storage = storage
        self.active_downloads = []

        self._build_ui()
        self._connect_downloads()
        self._setup_shortcuts()
        self.apply_theme_and_language()

        # Pierwsza karta startowa
        self.add_new_tab()

    def _build_ui(self):
        central = QWidget(self)
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Baner informacyjny po wejściu w tryb pełnoekranowy (F11)
        self.fullscreen_banner = QFrame(self)
        self.fullscreen_banner.setObjectName("FullscreenBanner")
        banner_layout = QHBoxLayout(self.fullscreen_banner)
        banner_layout.setContentsMargins(16, 8, 16, 8)
        self.fullscreen_label = QLabel()
        self.fullscreen_label.setAlignment(Qt.AlignCenter)
        self.fullscreen_label.setFont(QFont("Segoe UI", 11, QFont.Bold))
        banner_layout.addWidget(self.fullscreen_label)
        self.fullscreen_banner.hide()
        main_layout.addWidget(self.fullscreen_banner)

        # Górny pasek nawigacji + 3 kropki w prawym górnym rogu
        top_bar = QFrame(self)
        top_bar.setObjectName("TopBar")
        top_layout = QHBoxLayout(top_bar)
        top_layout.setContentsMargins(8, 6, 8, 6)
        top_layout.setSpacing(6)

        self.back_btn = QPushButton("◀")
        self.back_btn.setFixedSize(34, 34)
        self.back_btn.setCursor(Qt.PointingHandCursor)
        self.back_btn.clicked.connect(self._go_back)
        top_layout.addWidget(self.back_btn)

        self.forward_btn = QPushButton("▶")
        self.forward_btn.setFixedSize(34, 34)
        self.forward_btn.setCursor(Qt.PointingHandCursor)
        self.forward_btn.clicked.connect(self._go_forward)
        top_layout.addWidget(self.forward_btn)

        self.reload_btn = QPushButton("↻")
        self.reload_btn.setFixedSize(34, 34)
        self.reload_btn.setCursor(Qt.PointingHandCursor)
        self.reload_btn.clicked.connect(self._reload_page)
        top_layout.addWidget(self.reload_btn)

        self.home_btn = QPushButton("🏠")
        self.home_btn.setFixedSize(34, 34)
        self.home_btn.setCursor(Qt.PointingHandCursor)
        self.home_btn.clicked.connect(self._go_home)
        top_layout.addWidget(self.home_btn)

        self.address_bar = QLineEdit()
        self.address_bar.setObjectName("AddressBar")
        self.address_bar.setMinimumHeight(34)
        self.address_bar.returnPressed.connect(self._navigate_from_bar)
        top_layout.addWidget(self.address_bar)

        self.new_tab_btn = QPushButton("+")
        self.new_tab_btn.setFixedSize(34, 34)
        self.new_tab_btn.setCursor(Qt.PointingHandCursor)
        self.new_tab_btn.clicked.connect(self.add_new_tab)
        top_layout.addWidget(self.new_tab_btn)

        # Przycisk 3 kropek w prawym górnym rogu (obok guzików okna)
        self.menu_btn = QPushButton("⋮")
        self.menu_btn.setObjectName("MenuBtn")
        self.menu_btn.setFixedSize(36, 34)
        self.menu_btn.setFont(QFont("Segoe UI", 16, QFont.Bold))
        self.menu_btn.setCursor(Qt.PointingHandCursor)
        self.menu_btn.clicked.connect(self._open_three_dots_menu)
        top_layout.addWidget(self.menu_btn)

        main_layout.addWidget(top_bar)

        # Karty przeglądarki
        self.tabs = QTabWidget(self)
        self.tabs.setTabsClosable(True)
        self.tabs.setMovable(True)
        self.tabs.tabCloseRequested.connect(self._close_tab)
        self.tabs.currentChanged.connect(self._on_tab_changed)
        main_layout.addWidget(self.tabs)

        # Stały dolny pasek pobierania (zawsze widoczny w przeglądarce)
        self.download_bar = QFrame(self)
        self.download_bar.setObjectName("DownloadBar")
        dl_layout = QHBoxLayout(self.download_bar)
        dl_layout.setContentsMargins(12, 6, 12, 6)
        dl_layout.setSpacing(10)

        self.dl_status_label = QLabel("Swiftly Downloads")
        self.dl_status_label.setMinimumWidth(220)
        dl_layout.addWidget(self.dl_status_label)

        self.dl_progress = QProgressBar()
        self.dl_progress.setRange(0, 100)
        self.dl_progress.setValue(0)
        self.dl_progress.setMaximumWidth(240)
        dl_layout.addWidget(self.dl_progress)

        dl_layout.addStretch()

        self.dl_folder_btn = QPushButton("Otwórz folder")
        self.dl_folder_btn.setCursor(Qt.PointingHandCursor)
        self.dl_folder_btn.clicked.connect(self._open_downloads_folder)
        dl_layout.addWidget(self.dl_folder_btn)

        main_layout.addWidget(self.download_bar)

    def _connect_downloads(self):
        profile = QWebEngineProfile.defaultProfile()
        profile.downloadRequested.connect(self._on_download_requested)

    def _on_download_requested(self, download: QWebEngineDownloadItem):
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])

        default_dir = QStandardPaths.writableLocation(QStandardPaths.DownloadLocation)
        os.makedirs(default_dir, exist_ok=True)
        suggested_name = os.path.basename(download.path()) or "download.bin"
        save_path, _ = QFileDialog.getSaveFileName(
            self,
            t["menu_downloads"],
            os.path.join(default_dir, suggested_name)
        )
        if not save_path:
            download.cancel()
            return

        download.setPath(save_path)
        download.accept()
        self.active_downloads.append(download)
        self.download_bar.show()

        filename = os.path.basename(save_path)
        self.dl_status_label.setText(f"{t['download_started']} {filename}")
        self.dl_progress.setValue(0)

        download.downloadProgress.connect(
            lambda received, total: self._update_download_progress(filename, received, total)
        )
        download.finished.connect(
            lambda: self._finish_download(filename, save_path)
        )

    def _update_download_progress(self, filename, received, total):
        if total > 0:
            pct = int((received / total) * 100)
            self.dl_progress.setValue(max(0, min(100, pct)))
            self.dl_status_label.setText(f"{filename} ({pct}%)")
        else:
            self.dl_status_label.setText(f"{filename} ({received} B)")

    def _finish_download(self, filename, save_path):
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])
        self.dl_progress.setValue(100)
        self.dl_status_label.setText(f"{t['download_done']} {filename}")
        self.storage.add_download_record(filename, save_path, "completed")

    def _open_downloads_folder(self):
        dl_dir = QStandardPaths.writableLocation(QStandardPaths.DownloadLocation)
        os.makedirs(dl_dir, exist_ok=True)
        os.startfile(dl_dir)

    def _setup_shortcuts(self):
        QShortcut(QKeySequence("F11"), self).activated.connect(self.toggle_fullscreen)
        QShortcut(QKeySequence("Ctrl+T"), self).activated.connect(self.add_new_tab)
        QShortcut(QKeySequence("Ctrl+W"), self).activated.connect(lambda: self._close_tab(self.tabs.currentIndex()))
        QShortcut(QKeySequence("Ctrl+L"), self).activated.connect(self._focus_address_bar)
        QShortcut(QKeySequence("F5"), self).activated.connect(self._reload_page)

    def toggle_fullscreen(self):
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])
        if self.isFullScreen():
            self.showNormal()
            self.fullscreen_banner.hide()
        else:
            self.showFullScreen()
            self.fullscreen_label.setText(t["fullscreen_banner"])
            self.fullscreen_banner.show()

    def _focus_address_bar(self):
        self.address_bar.setFocus()
        self.address_bar.selectAll()

    def current_tab(self):
        w = self.tabs.currentWidget()
        return w if isinstance(w, BrowserTabPage) else None

    def add_new_tab(self, url=None):
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])
        tab = BrowserTabPage(self.storage, self, self.tabs)
        idx = self.tabs.addTab(tab, t["new_tab"])
        self.tabs.setCurrentIndex(idx)
        if url:
            tab.navigate_to(url)
        return tab

    def _close_tab(self, index):
        if self.tabs.count() <= 1:
            tab = self.current_tab()
            if tab:
                tab.show_start_tab()
            return
        widget = self.tabs.widget(index)
        self.tabs.removeTab(index)
        if widget:
            widget.deleteLater()

    def _on_tab_changed(self, index):
        tab = self.current_tab()
        if not tab:
            return
        if tab.is_start_tab:
            self.address_bar.setText("")
        else:
            self.address_bar.setText(tab.web_view.url().toString())

    def update_tab_title(self, tab, title):
        idx = self.tabs.indexOf(tab)
        if idx >= 0:
            short = (title[:22] + "…") if len(title) > 23 else title
            self.tabs.setTabText(idx, short)

    def _navigate_from_bar(self):
        tab = self.current_tab()
        if tab:
            tab.navigate_to(self.address_bar.text())

    def _go_back(self):
        tab = self.current_tab()
        if tab and not tab.is_start_tab and tab.web_view.history().canGoBack():
            tab.web_view.back()

    def _go_forward(self):
        tab = self.current_tab()
        if tab and not tab.is_start_tab and tab.web_view.history().canGoForward():
            tab.web_view.forward()

    def _reload_page(self):
        tab = self.current_tab()
        if tab and not tab.is_start_tab:
            tab.web_view.reload()

    def _go_home(self):
        tab = self.current_tab()
        if tab:
            tab.show_start_tab()

    # ==========================================================================
    # MENU TRZECH KROPEK (HISTORIA, POBRANE PLIKI, WIĘCEJ, USTAWIENIA)
    # ==========================================================================
    def _open_three_dots_menu(self):
        from PyQt5.QtWidgets import QMenu
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])

        menu = QMenu(self)
        act_history = menu.addAction(t["menu_history"])
        act_downloads = menu.addAction(t["menu_downloads"])

        more_menu = menu.addMenu(t["menu_more"])
        act_screenshot = more_menu.addAction(t["more_screenshot"])
        act_clear_hist = more_menu.addAction(t["more_clear_history"])
        act_about = more_menu.addAction(t["more_about"])

        menu.addSeparator()
        act_settings = menu.addAction(t["menu_settings"])

        chosen = menu.exec_(self.menu_btn.mapToGlobal(self.menu_btn.rect().bottomLeft()))
        if chosen == act_history:
            dlg = HistoryDialog(self.storage, lambda u: self.add_new_tab(u), self)
            dlg.exec_()
        elif chosen == act_downloads:
            dlg = DownloadsDialog(self.storage, self)
            dlg.exec_()
        elif chosen == act_settings:
            dlg = SettingsDialog(self.storage, is_first_run=False, parent=self)
            if dlg.exec_() == QDialog.Accepted:
                self.apply_theme_and_language()
        elif chosen == act_screenshot:
            self._take_screenshot()
        elif chosen == act_clear_hist:
            self.storage.clear_history()
            QMessageBox.information(self, "Swiftly", t["clear_done"])
        elif chosen == act_about:
            QMessageBox.information(
                self,
                t["more_about"],
                "Swiftly Browser\nPython + PyQt5 QtWebEngine\nWindows 8.1 Compatible\nSkrót pełnego ekranu: F11"
            )

    def _take_screenshot(self):
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])
        tab = self.current_tab()
        if not tab:
            return
        pixmap = tab.grab()
        default_dir = QStandardPaths.writableLocation(QStandardPaths.PicturesLocation)
        os.makedirs(default_dir, exist_ok=True)
        fname = f"swiftly_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        out_path, _ = QFileDialog.getSaveFileName(
            self, t["more_screenshot"], os.path.join(default_dir, fname), "PNG (*.png)"
        )
        if out_path and isinstance(pixmap, QPixmap):
            pixmap.save(out_path, "PNG")
            QMessageBox.information(self, "Swiftly", f"{t['screenshot_saved']} {out_path}")

    def apply_theme_and_language(self):
        lang = self.storage.config.get("language", "pl")
        t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])
        dark = self.storage.config.get("theme", "light") == "dark"

        self.setWindowTitle(t["app_name"])
        self.address_bar.setPlaceholderText(t["address_placeholder"])
        self.fullscreen_label.setText(t["fullscreen_banner"])
        self.dl_folder_btn.setText(t["open_folder"])
        self.download_bar.setVisible(self.storage.config.get("show_download_bar", True))

        if dark:
            self.setStyleSheet("""
                QMainWindow { background-color: #0b1220; color: #f1f5f9; }
                QFrame#TopBar { background-color: #111c33; border-bottom: 1px solid #1e293b; }
                QFrame#DownloadBar { background-color: #111c33; border-top: 1px solid #1e293b; color: #e2e8f0; }
                QFrame#FullscreenBanner { background-color: #1d4ed8; color: #ffffff; }
                QLabel { color: #e2e8f0; }
                QLineEdit#AddressBar {
                    background-color: #0f172a; color: #f8fafc;
                    border: 1px solid #334155; border-radius: 6px; padding: 0 10px;
                }
                QPushButton {
                    background-color: #1e293b; color: #f8fafc;
                    border: 1px solid #334155; border-radius: 6px;
                }
                QPushButton:hover { background-color: #2563eb; }
                QTabWidget::pane { border: none; }
                QTabBar::tab {
                    background: #0f172a; color: #94a3b8;
                    padding: 7px 14px; border: 1px solid #1e293b; margin-right: 2px;
                }
                QTabBar::tab:selected { background: #1e293b; color: #38bdf8; }
            """)
        else:
            self.setStyleSheet("""
                QMainWindow { background-color: #f8fafc; color: #0f172a; }
                QFrame#TopBar { background-color: #ffffff; border-bottom: 1px solid #e2e8f0; }
                QFrame#DownloadBar { background-color: #ffffff; border-top: 1px solid #e2e8f0; color: #0f172a; }
                QFrame#FullscreenBanner { background-color: #2563eb; color: #ffffff; }
                QLabel { color: #0f172a; }
                QLineEdit#AddressBar {
                    background-color: #f1f5f9; color: #0f172a;
                    border: 1px solid #cbd5e1; border-radius: 6px; padding: 0 10px;
                }
                QPushButton {
                    background-color: #f1f5f9; color: #0f172a;
                    border: 1px solid #cbd5e1; border-radius: 6px;
                }
                QPushButton:hover { background-color: #2563eb; color: #ffffff; }
                QTabWidget::pane { border: none; }
                QTabBar::tab {
                    background: #e2e8f0; color: #334155;
                    padding: 7px 14px; border: 1px solid #cbd5e1; margin-right: 2px;
                }
                QTabBar::tab:selected { background: #ffffff; color: #1d4ed8; font-weight: bold; }
            """)

        for i in range(self.tabs.count()):
            w = self.tabs.widget(i)
            if isinstance(w, BrowserTabPage):
                w.refresh_settings()


# ==============================================================================
# PUNKT WEJŚCIA APLIKACJI
# ==============================================================================
def main():
    # Flagi sprzyjające starszym GPU / Windows 8.1
    os.environ.setdefault("QTWEBENGINE_CHROMIUM_FLAGS", "--ignore-gpu-blocklist --enable-webgl")
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)
    app.setApplicationName("Swiftly")

    storage = StorageManager()

    # Ekran konfiguracji po pierwszym uruchomieniu
    if not storage.config.get("first_run_done", False):
        wizard = SettingsDialog(storage, is_first_run=True)
        wizard.exec_()

    lang = storage.config.get("language", "pl")
    t = TRANSLATIONS.get(lang, TRANSLATIONS["pl"])

    main_win = SwiftlyMainWindow(storage)

    def launch_main_window():
        main_win.resize(1200, 780)
        main_win.show()

    splash = SwiftlySplashScreen(tagline=t["splash_tagline"], on_finished=launch_main_window)
    splash.showFullScreen()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
