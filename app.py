#!/usr/bin/env python3
"""AI Hub for Linux - Qt6/QtWebEngine port of the Android AI Hub app.

All-in-one AI assistants aggregator with tabbed interface, persistent sessions,
privacy-first browsing, and Material Design-inspired UI.

Based on the original AI Hub for Android by Silent Coder (https://github.com/SilentCoderHere/aihub)
"""

import sys
import os
import json
import functools
from typing import Optional, List, Dict, Any, Set, Tuple

# Try to import PyQt6 core modules
QTWEBENGINE_AVAILABLE = True

try:
    from PyQt6.QtCore import (
        Qt, QUrl, QSize, QPoint, QRect, QTimer, QObject, pyqtSignal,
        pyqtSlot, QMargins, QSettings, QLocale, QTranslator, QThread,
        QModelIndex, QEvent, QPropertyAnimation, QEasingCurve, QFile, QTimer
    )
    from PyQt6.QtGui import (
        QAction, QIcon, QFont, QColor, QCursor, QKeySequence,
        QPalette, QDesktopServices, QPainter, QLinearGradient, QPolygonF
    )
except ImportError as e:
    QTWEBENGINE_AVAILABLE = False

# Import QtWidgets (excluding QShortcut, which has limited availability)
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QTabWidget, QVBoxLayout, QHBoxLayout, QFrame, QLabel, QPushButton, QSpacerItem, QSizePolicy, QMessageBox, QDialog, QDialogButtonBox, QLineEdit, QToolBar, QStyle, QSlider, QStyleFactory, QStyledItemDelegate, QListWidget, QListWidgetItem, QGroupBox, QCheckBox, QComboBox, QSpinBox, QDialogButtonBox, QFontComboBox, QColorDialog, QWidgetAction, QStatusBar, QSizeGrip, QTextEdit
# QAction is imported from PyQt6.QtGui and has built-in shortcut support
from PyQt6.QtGui import QAction

# Import WebEngine widgets if available
if QTWEBENGINE_AVAILABLE:
    try:
        from PyQt6.QtWebEngineWidgets import QWebEngineView, QWebEngineProfile
    except ImportError:
        QTWEBENGINE_AVAILABLE = False

# Define stub QWebEngineView if WebEngine is not available
if not QTWEBENGINE_AVAILABLE:
    class QWebEngineView(QWidget):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
        def load(self, *args): pass
        def setUrl(self, *args): pass
        def url(self): return ""
        def setZoomFactor(self, *args): pass
        def zoomFactor(self): return 1.0
        def setVisible(self, *args): pass
        def setEnabled(self, *args): pass
        def setMinimumSize(self, *args): pass
        def setMaximumSize(self, *args): pass
        def sizeHint(self): return super().sizeHint()
        def minimumSizeHint(self): return super().minimumSizeHint()
        def setSizePolicy(self, *args): pass
        def minimumSize(self): return super().minimumSize()
        def maximumSize(self): return super().maximumSize()
        def heightForWidth(self, *args): return super().heightForWidth(*args)
        def widthForHeight(self, *args): return super().widthForHeight(*args)

# Settings manager class
class SettingsManager:
    """Manages application settings."""
    
    def __init__(self, config: Dict[str, Any]):
        self._config = config
        self._callbacks: List[callable] = []
    
    @property
    def settings(self) -> Dict[str, Any]:
        """Return the current settings."""
        return self._config
    
    def add_callback(self, callback: callable) -> None:
        """Add a callback for when settings change."""
        self._callbacks.append(callback)
    
    def remove_callback(self, callback: callable) -> None:
        """Remove a callback."""
        if callback in self._callbacks:
            self._callbacks.remove(callback)
    
    def update_settings(self, updates: Dict[str, Any]) -> None:
        """Update settings with new values."""
        self._config.update(updates)
        # Save config
        CONFIG_FILE = os.path.expanduser("~/.config/aihub-desktop/config.json")
        os.makedirs(os.path.dirname(CONFIG_FILE), exist_ok=True)
        with open(CONFIG_FILE, "w") as f:
            json.dump(self._config, f, indent=2)
        # Notify callbacks
        for callback in self._callbacks:
            try:
                callback(self._config)
            except Exception:
                pass
    class QWebEngineView(QWidget):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
        def load(self, *args): pass
        def setUrl(self, *args): pass
        def url(self): return ""
        def setZoomFactor(self, *args): pass
        def zoomFactor(self): return 1.0
        def title(self): return ""
        def setTitle(self, *args): pass
        def setZoomFactor(self, *args): pass
        def setVisible(self, *args): pass
        def setParent(self, *args): pass
        def setDisabled(self, *args): pass
        def setEnabled(self, *args): pass
        def setMinimumSize(self, *args): pass
        def setMaximumSize(self, *args): pass
        def sizeHint(self): return super().sizeHint()
        def sizePolicy(self): return super().sizePolicy()
        def setSizePolicy(self, *args): pass
        def minimumSizeHint(self): return super().minimumSizeHint()
        def minimumSize(self): return super().minimumSize()
        def maximumSize(self): return super().maximumSize()
        def heightForWidth(self, *args): return super().heightForWidth(*args)
        def widthForHeight(self, *args): return super().widthForHeight(*args)
        def sizePolicy(self): return QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
    class QWebEngineProfile:
        def __init__(self, *args, **kwargs): pass
        def clearHttpCache(self): pass
        def cookieStore(self): pass

# ---------------------------------------------------------------------------
# Application constants
# ---------------------------------------------------------------------------

APP_NAME = "AI Hub"
ORG_NAME = "AIHub"
VERSION = "0.1.0-beta"

CONFIG_FILE = os.path.expanduser("~/.config/aihub-desktop/config.json")
DATA_DIR = os.path.expanduser("~/.config/aihub-desktop/data")
CACHE_DIR = os.path.expanduser("~/.cache/aihub-desktop")

# Default AI services configuration (matching the Android app's config data)
DEFAULT_AI_SERVICES = [
    {"id": "chatgpt", "name": "ChatGPT", "url": "https://chat.openai.com", "category": "popular",
     "privacy": "Focused", "pricing": "Freemium", "accent_color": "#10a37f"},
    {"id": "claude", "name": "Claude", "url": "https://claude.ai", "category": "popular",
     "privacy": "Focused", "pricing": "Freemium", "accent_color": "#635bff"},
    {"id": "gemini", "name": "Gemini", "url": "https://gemini.google.com", "category": "popular",
     "privacy": "Friendly", "pricing": "Free", "accent_color": "#ffb800"},
    {"id": "grok", "name": "Grok", "url": "https://grok.x.ai", "category": "popular",
     "privacy": "Friendly", "pricing": "Free", "accent_color": "#800080"},
    {"id": "perplexity", "name": "Perplexity", "url": "https://perplexity.ai", "category": "popular",
     "privacy": "Focused", "pricing": "Freemium", "accent_color": "#00d8b6"},
]

# StevenBlack hosts list domains (simplified - in production, fetch from config repo)
BLOCKED_DOMAINS = [
    "doubleclick.net",
    "googlesyndication.com",
    "facebook.net",
    "analytics.google.com",
    "collect.twitter.com",
    "ads.google.com",
    "ad.doubleclick.net",
]

# ---------------------------------------------------------------------------
# Helper functions and data classes
# ---------------------------------------------------------------------------

def load_config() -> Dict[str, Any]:
    """Load application configuration from disk."""
    default = {
        "font_size": 16,
        "font_family": "sans-serif",
        "enable_zoom": True,
        "third_party_cookies": True,
        "block_ads_trackers": True,
        "desktop_view": False,
        "max_keep_alive": 9999,
        "update_frequency": 3,
        "proxy_enabled": False,
        "proxy_type": "http",
        "proxy_host": "",
        "proxy_port": 8080,
        "favorite_services": [],
        "service_order": [],
        "enabled_services": [s["id"] for s in DEFAULT_AI_SERVICES],
        "default_service": DEFAULT_AI_SERVICES[0]["id"] if DEFAULT_AI_SERVICES else "",
        "custom_js": "",
        "custom_css": "",
        "load_last_opened": True,
    }
    
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                user_config = json.load(f)
                default.update(user_config)
        except (json.JSONDecodeError, IOError):
            pass
    
    return default


def save_config(config: Dict[str, Any]) -> None:
    """Save application configuration to disk."""
    os.makedirs(os.path.dirname(CONFIG_FILE), exist_ok=True)
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)


def load_services_data() -> List[Dict[str, Any]]:
    """Load AI services configuration."""
    return DEFAULT_AI_SERVICES.copy()


def get_blocked_domains() -> Set[str]:
    """Get the set of domains to block."""
    return set(BLOCKED_DOMAINS)


# ---------------------------------------------------------------------------
# Main application window
# ---------------------------------------------------------------------------

class AiHubWindow(QMainWindow):
    """Main application window for AI Hub."""
    
    def __init__(self, config: Dict[str, Any], parent: Optional[QWidget] = None):
        super().__init__(parent)
        
        self._config = config
        self._services: List[Dict[str, Any]] = load_services_data()
        self._blocked_domains: Set[str] = get_blocked_domains()
        self._settings_manager = SettingsManager(config)
        
        # Initialize WebEngine profile if available
        if QTWEBENGINE_AVAILABLE:
            self._profile = QWebEngineProfile(self)
            # Set up blocking domains
            self._profile._blocked_domains = self._blocked_domains
        else:
            self._profile = None
        
        # Set up the main window
        self._init_ui()
        self._init_menu()
        self._init_toolbar()
        self._init_tabs()
        
        # Load last opened service or show onboarding
        self._load_last_service()
    
    def _init_ui(self) -> None:
        """Initialize the user interface."""
        self.setWindowTitle(f"{APP_NAME} {VERSION}")
        self.resize(1200, 800)
        
        # Set style FIRST (must be before creating widgets with palette)
        self.setStyle(QStyleFactory.create("Fusion"))
        
        # Set application palette for light/dark mode
        self._setup_palette()
    
    def _setup_palette(self) -> None:
        """Set up the color palette."""
        palette = QPalette()
        
        # Material-inspired colors
        palette.setColor(QPalette.ColorRole.Window, QColor('#fafafa'))
        palette.setColor(QPalette.ColorRole.WindowText, QColor('#212121'))
        palette.setColor(QPalette.ColorRole.Base, QColor('#ffffff'))
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor('#ffffff'))
        palette.setColor(QPalette.ColorRole.ToolTipBase, QColor('#212121'))
        palette.setColor(QPalette.ColorRole.ToolTipText, QColor('#fffff0'))
        palette.setColor(QPalette.ColorRole.Text, QColor('#212121'))
        palette.setColor(QPalette.ColorRole.Button, QColor('#fafafa'))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor('#212121'))
        palette.setColor(QPalette.ColorRole.BrightText, QColor('#f00'))
        palette.setColor(QPalette.ColorRole.Highlight, QColor('#10a37f'))
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor('#ffffff'))
        
        self.setPalette(palette)
    
    def _init_menu(self) -> None:
        """Initialize the menu bar."""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        clear_cache_action = QAction("Clear Cache", self)
        clear_cache_action.setShortcut("Ctrl+L")
        clear_cache_action.triggered.connect(self._clear_cache)
        file_menu.addAction(clear_cache_action)
        
        clear_all_data_action = QAction("Clear All Data", self)
        clear_all_data_action.triggered.connect(self._clear_all_data)
        file_menu.addAction(clear_all_data_action)
        
        # Settings menu
        settings_menu = menubar.addMenu("Settings")
        
        settings_action = QAction("Settings...", self)
        settings_action.setShortcut("Ctrl,")
        settings_action.triggered.connect(self._open_settings)
        settings_menu.addAction(settings_action)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        about_action = QAction("About AI Hub", self)
        about_action.triggered.connect(self._show_about)
        help_menu.addAction(about_action)
        
        # Onboarding first time
        self._first_run = not os.path.exists(CONFIG_FILE) or not self._config.get("initialized", False)
    
    def _init_toolbar(self) -> None:
        """Initialize the toolbar."""
        self._toolbar = QToolBar("Main Toolbar")
        self._toolbar.setIconSize(QSize(24, 24))
        self.addToolBar(Qt.ToolBarArea.TopToolBarArea, self._toolbar)
        
        # Back action
        back_action = QAction("← Back", self)
        back_action.setShortcut(QKeySequence(Qt.Key.Key_Left))
        back_action.triggered.connect(self._go_back)
        self._toolbar.addAction(back_action)
        
        # Forward action
        forward_action = QAction("→ Forward", self)
        forward_action.setShortcut(QKeySequence(Qt.Key.Key_Right))
        forward_action.triggered.connect(self._go_forward)
        self._toolbar.addAction(forward_action)
        
        # Reload action
        reload_action = QAction("Reload", self)
        reload_action.setShortcut(QKeySequence(Qt.Key.Key_F5))
        reload_action.triggered.connect(self._reload_current)
        self._toolbar.addAction(reload_action)
        
        # Address bar
        self._address_bar = QLineEdit()
        self._address_bar.returnPressed.connect(self._navigate_to_address)
        self._toolbar.addWidget(self._address_bar)
        
        # Home action
        home_action = QAction("Home", self)
        home_action.triggered.connect(self._go_home)
        self._toolbar.addAction(home_action)
        
        # Settings toggle (compact)
        settings_toggle = QAction("⋮", self)
        settings_toggle.triggered.connect(self._open_settings)
        self._toolbar.addAction(settings_toggle)
    
    def _init_tabs(self) -> None:
        """Initialize the tab widget."""
        self._tab_widget = QTabWidget()
        self._tab_widget.setDocumentMode(True)
        self._tab_widget.setTabsClosable(True)
        self._tab_widget.tabCloseRequested.connect(self._on_tab_close_requested)
        self._tab_widget.currentChanged.connect(self._on_tab_changed)
        
        # Tab bar middle-click to close (using custom signal handling)
        self._tab_widget.setMovable(True)
        
        self.setCentralWidget(self._tab_widget)
        
        # Connect tab link press
    
    def _create_service_tab(self, service: Dict[str, Any], index: int = -1) -> QWebEngineView:
        """Create a new tab for an AI service."""
        if QTWEBENGINE_AVAILABLE:
            view = QWebEngineView()
            
            # Connect signals
            view.loadProgress.connect(self._on_service_load_progress)
            view.loadFinished.connect(functools.partial(self._on_service_load_finished, service))
            
            # Load the service URL
            url = service.get("url", "https://aihub.foss")
            view.load(QUrl(url))
            
            # Set tooltip with URL
            view.setToolTip(service.get("url", ""))
            
            # Set window title hint
            view.setWindowTitle(service["name"])
            
            return view
        else:
            # Fallback widget when WebEngine is not available
            widget = QWidget()
            layout = QVBoxLayout(widget)
            label = QLabel(f"{service['name']}\n\nURL: {service.get('url', 'N/A')}\n\n"
                          "Qt WebEngine is not available in this environment.\n"
                          "See README for installation requirements.")
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(label)
            return widget  # type: ignore
    
    # -------------------------------------------------------------------
    # Event handlers
    # -------------------------------------------------------------------
    
    def _on_service_load_progress(self, progress: int) -> None:
        """Handle load progress changes."""
        pass  # Could update URL bar, etc.
    
    def _on_service_load_finished(self, service: Dict[str, Any], success: bool) -> None:
        """Handle page load finished."""
        url = str(service.get("url", ""))
        if success:
            # Update address bar
            pass
        else:
            # Show error
            pass
    
    def _on_js_alert(self, message: str) -> None:
        """Handle JavaScript alert."""
        QMessageBox.information(self, "AI Hub", message)
    
    def _on_js_confirm(self, service: Dict[str, Any], message: str, default: bool) -> bool:
        """Handle JavaScript confirm."""
        reply = QMessageBox.question(
            self, "AI Hub", message,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No if default else QMessageBox.StandardButton.Yes
        )
        return reply == QMessageBox.StandardButton.Yes
    
    def _on_js_prompt(self, service: Dict[str, Any], message: str, default: str) -> str:
        """Handle JavaScript prompt."""
        text, ok = QInputDialog.getText(self, "AI Hub", message, QLineEdit.EchoMode.Normal, default)
        if ok and text:
            return text
        return default
    
    def _on_js_before_unload(self, service: Dict[str, Any], message: str) -> None:
        """Handle before unload."""
        pass
    
    # -------------------------------------------------------------------
    # Navigation handlers
    # -------------------------------------------------------------------
    
    def _go_back(self) -> None:
        """Go back in the current tab."""
        current_widget = self._tab_widget.currentWidget()
        if QTWEBENGINE_AVAILABLE and hasattr(current_widget, 'can_go_back') and current_widget.can_go_back():
            current_widget.go_back()
        else:
            QApplication.quit()
    
    def _go_forward(self) -> None:
        """Go forward in the current tab."""
        current_widget = self._tab_widget.currentWidget()
        if QTWEBENGINE_AVAILABLE and hasattr(current_widget, 'can_go_forward') and current_widget.can_go_forward():
            current_widget.go_forward()
    
    def _reload_current(self) -> None:
        """Reload the current page."""
        current_widget = self._tab_widget.currentWidget()
        if QTWEBENGINE_AVAILABLE and hasattr(current_widget, 'reload'):
            current_widget.reload()
    
    def _navigate_to_address(self) -> None:
        """Navigate to the address bar entry."""
        text = self._address_bar.text().strip()
        if not text:
            return
        
        url_text = text
        if not url_text.startswith(("http://", "https://")):
            url_text = "https://" + url_text
        
        current_widget = self._tab_widget.currentWidget()
        if QTWEBENGINE_AVAILABLE and hasattr(current_widget, 'load'):
            current_widget.load(QUrl(url_text))
    
    def _go_home(self) -> None:
        """Go to the home page."""
        services = load_services_data()
        if services:
            current_widget = self._tab_widget.currentWidget()
            if QTWEBENGINE_AVAILABLE and hasattr(current_widget, 'load'):
                current_widget.load(QUrl(services[0].get("url", "https://aihub.foss")))
    
    def _on_tab_changed(self, index: int) -> None:
        """Handle tab change."""
        widget = self._tab_widget.widget(index)
        if QTWEBENGINE_AVAILABLE and hasattr(widget, '_title'):
            url = str(widget.url()) if hasattr(widget, 'url') else ""
            self._address_bar.setText(url)
            
            # Update window title
            title = widget._title or APP_NAME
            self.setWindowTitle(f"{title} - {APP_NAME}")
        else:
            self._address_bar.setText("")
            self.setWindowTitle(f"{APP_NAME} {VERSION}")
    
    def _on_tab_close_requested(self, index: int) -> None:
        """Handle tab close request."""
        widget = self._tab_widget.widget(index)
        # Don't close the last tab
        if self._tab_widget.count() > 1:
            self._tab_widget.removeTab(index)
            widget.deleteLater() if QTWEBENGINE_AVAILABLE and hasattr(widget, 'deleteLater') else None
        else:
            # Instead of closing, reload or show new service
            if QTWEBENGINE_AVAILABLE and hasattr(widget, 'reload'):
                widget.reload()
    
    def _on_tab_bar_clicked(self, index: int) -> None:
        """Handle tab bar click (middle click to close, etc.)."""
        pass
    
    # -------------------------------------------------------------------
    # Settings and utilities
    # -------------------------------------------------------------------
    
    def _clear_cache(self) -> None:
        """Clear the web cache."""
        if QTWEBENGINE_AVAILABLE and self._profile:
            self._profile.clearHttpCache()
            QMessageBox.information(self, "Cache Cleared", "Web cache has been cleared.")
        else:
            QMessageBox.information(self, "Cache Cleared", "Cache clearing not available.")
    
    def _clear_all_data(self) -> None:
        """Clear all user data (cache, cookies, local storage)."""
        if QTWEBENGINE_AVAILABLE and self._profile:
            self._profile.clearHttpCache()
            # Clear cookies
            if hasattr(self._profile, 'cookieStore'):
                self._profile.cookieStore().deleteAllCookies()
            QMessageBox.information(self, "Data Cleared", "All browsing data has been cleared.")
        else:
            QMessageBox.information(self, "Data Cleared", "Data clearing not available.")
    
    def _open_settings(self) -> None:
        """Open the settings dialog."""
        dialog = AiHubWindow.SettingsDialog(self._config, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self._config = dialog.get_config()
            save_config(self._config)
            # Apply new settings to all tabs
            self._apply_settings_to_all_tabs()
    
    def _apply_settings_to_all_tabs(self) -> None:
        """Apply current settings to all open tabs."""
        for i in range(self._tab_widget.count()):
            widget = self._tab_widget.widget(i)
            if QTWEBENGINE_AVAILABLE and hasattr(widget, 'setZoomFactor'):
                self._apply_service_settings(widget, {"id": "current"})
    
    def _show_about(self) -> None:
        """Show the about dialog."""
        QMessageBox.about(
            self, f"About {APP_NAME}",
            f"<h2>{APP_NAME} {VERSION}</h2>"
            f"<p>A lightweight, privacy-focused native Linux desktop application "
            f"that brings AI assistants together in a single tabbed interface.</p>"
            f"<p>Built with PyQt6 and QtWebEngine</p>"
            f"<p>Based on the Android AI Hub app by Silent Coder</p>"
        )
    
    def _load_last_service(self) -> None:
        """Load the last opened service or show onboarding."""
        # Check if this is first run
        if self._first_run or not self._config.get("initialized", False):
            self._show_onboarding()
        else:
            # Try to restore last opened service
            last_service = self._config.get("last_service_id", "")
            services = {s["id"]: s for s in self._services}
            
            if last_service and last_service in services:
                self._open_service(last_service)
            elif self._services:
                self._open_service(self._services[0]["id"])
            else:
                self._show_onboarding()
    
    def _show_onboarding(self) -> None:
        """Show the onboarding/welcome screen."""
        # Create a welcome tab with featured services
        if self._tab_widget.count() == 1:
            # Check if there's only a placeholder/welcome tab
            widget = self._tab_widget.widget(0)
            if not (QTWEBENGINE_AVAILABLE and hasattr(widget, 'load')):
                # Remove placeholder and add actual services
                self._tab_widget.removeTab(0)
        
        # Add some featured services as onboarding
        for i, service in enumerate(self._services[:3]):
            view = self._create_service_tab(service)
            idx = self._tab_widget.addTab(view, service["name"])
            # Set tooltip with URL
            if QTWEBENGINE_AVAILABLE and hasattr(view, 'setToolTip'):
                view.setToolTip(service.get("url", ""))
        
        # Mark as initialized
        self._config["initialized"] = True
        save_config(self._config)
    
    def _open_service(self, service_id: str) -> None:
        """Open a specific service."""
        service = next((s for s in self._services if s["id"] == service_id), None)
        if not service:
            return
        
        # Check if service already has a tab
        for i in range(self._tab_widget.count()):
            widget = self._tab_widget.widget(i)
            if QTWEBENGINE_AVAILABLE and hasattr(widget, 'load'):
                # For now, just focus on it
                self._tab_widget.setCurrentIndex(i)
                return
        
        # Create new tab
        view = self._create_service_tab(service)
        idx = self._tab_widget.addTab(view, service["name"])
        self._tab_widget.setCurrentIndex(idx)
        
        # Save last opened
        self._config["last_service_id"] = service_id
        save_config(self._config)
    
    def _on_tab_bar_middle_click(self, index: int) -> None:
        """Handle middle click on tab bar."""
        widget = self._tab_widget.widget(index)
        if QTWEBENGINE_AVAILABLE and hasattr(widget, 'deleteLater'):
            self._tab_widget.removeTab(index)
    
    # -------------------------------------------------------------------
    # Settings dialog (nested class)
    # -------------------------------------------------------------------------
    
    class SettingsDialog(QDialog):
        """Settings dialog for AI Hub."""
        
        def __init__(self, config: Dict[str, Any], parent: Optional[QWidget] = None):
            super().__init__(parent)
            self._config = config
            self._original_config = dict(config)
            
            self.setWindowTitle("Settings")
            self.resize(500, 600)
            self.setModal(True)
            
            self._init_ui()
        
        def _init_ui(self) -> None:
            """Initialize the settings UI."""
            layout = QVBoxLayout(self)
            
            # Create tabs
            tab_widget = QTabWidget()
            
            # General tab
            general_widget = self._create_general_tab()
            tab_widget.addTab(general_widget, "General")
            
            # Network tab
            network_widget = self._create_network_tab()
            tab_widget.addTab(network_widget, "Network")
            
            # Injection tab
            injection_widget = self._create_injection_tab()
            tab_widget.addTab(injection_widget, "Injection")
            
            # About tab
            about_widget = self._create_about_tab()
            tab_widget.addTab(about_widget, "About")
            
            layout.addWidget(tab_widget)
            
            # Buttons
            button_box = QDialogButtonBox(
                QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
            )
            button_box.accepted.connect(self.accept)
            button_box.rejected.connect(self.reject)
            layout.addWidget(button_box)
        
        def _create_general_tab(self) -> QWidget:
            """Create the general settings tab."""
            widget = QWidget()
            layout = QVBoxLayout(widget)
            
            # Font size
            font_group = QGroupBox("Appearance")
            font_layout = QVBoxLayout(font_group)
            
            self._font_size_spin = QSpinBox()
            self._font_size_spin.setRange(10, 32)
            self._font_size_spin.setValue(self._config.get("font_size", 16))
            font_layout.addWidget(QLabel("Font Size:"))
            font_layout.addWidget(self._font_size_spin)
            
            self._font_family_combo = QComboBox()
            self._font_family_combo.addItems(["sans-serif", "serif", "monospace", "Arial", "Roboto"])
            self._font_family_combo.setCurrentText(self._config.get("font_family", "sans-serif"))
            font_layout.addWidget(QLabel("Font Family:"))
            font_layout.addWidget(self._font_family_combo)
            
            self._enable_zoom_check = QCheckBox("Enable zoom controls")
            self._enable_zoom_check.setChecked(self._config.get("enable_zoom", True))
            font_layout.addWidget(self._enable_zoom_check)
            
            self._desktop_view_check = QCheckBox("Desktop view mode")
            self._desktop_view_check.setChecked(self._config.get("desktop_view", False))
            font_layout.addWidget(self._desktop_view_check)
            
            layout.addWidget(font_group)
            
            # Services
            services_group = QGroupBox("Services")
            services_layout = QVBoxLayout(services_group)
            
            self._enable_services_check = QCheckBox("Enable AI Hub services")
            # enabled_services is a list, convert to boolean for checkbox
            enabled_services = self._config.get("enabled_services", [s["id"] for s in DEFAULT_AI_SERVICES])
            self._enable_services_check.setChecked(len(enabled_services) > 0)
            services_layout.addWidget(self._enable_services_check)
            
            layout.addWidget(services_group)
            
            # Buttons to manage services
            btn_layout = QHBoxLayout()
            self._manage_services_btn = QPushButton("Manage Services...")
            self._manage_services_btn.clicked.connect(self._manage_services)
            btn_layout.addWidget(self._manage_services_btn)
            
            self._add_service_btn = QPushButton("Add Service...")
            self._add_service_btn.clicked.connect(self._add_service)
            btn_layout.addWidget(self._add_service_btn)
            
            layout.addLayout(btn_layout)
            
            return widget
        
        def _create_network_tab(self) -> QWidget:
            """Create the network settings tab."""
            widget = QWidget()
            layout = QVBoxLayout(widget)
            
            # Proxy settings
            proxy_group = QGroupBox("Proxy")
            proxy_layout = QVBoxLayout(proxy_group)
            
            self._proxy_enabled_check = QCheckBox("Use proxy")
            self._proxy_enabled_check.setChecked(self._config.get("proxy_enabled", False))
            proxy_layout.addWidget(self._proxy_enabled_check)
            
            proxy_type_layout = QHBoxLayout()
            proxy_type_layout.addWidget(QLabel("Type:"))
            self._proxy_type_combo = QComboBox()
            self._proxy_type_combo.addItems(["HTTP", "SOCKS5"])
            self._proxy_type_combo.setCurrentText(
                self._config.get("proxy_type", "HTTP")
            )
            proxy_type_layout.addWidget(self._proxy_type_combo)
            proxy_layout.addLayout(proxy_type_layout)
            
            proxy_host_layout = QHBoxLayout()
            proxy_host_layout.addWidget(QLabel("Host:"))
            self._proxy_host_edit = QLineEdit(self._config.get("proxy_host", ""))
            proxy_host_layout.addWidget(self._proxy_host_edit)
            proxy_layout.addLayout(proxy_host_layout)
            
            proxy_port_layout = QHBoxLayout()
            proxy_port_layout.addWidget(QLabel("Port:"))
            self._proxy_port_spin = QSpinBox()
            self._proxy_port_spin.setRange(1, 65535)
            self._proxy_port_spin.setValue(self._config.get("proxy_port", 8080))
            proxy_port_layout.addWidget(self._proxy_port_spin)
            proxy_layout.addLayout(proxy_port_layout)
            
            layout.addWidget(proxy_group)
            
            # Domain blocking
            blocking_group = QGroupBox("Domain Blocking")
            blocking_layout = QVBoxLayout(blocking_group)
            
            self._block_ads_check = QCheckBox("Block ads and trackers")
            self._block_ads_check.setChecked(self._config.get("block_ads_trackers", True))
            blocking_layout.addWidget(self._block_ads_check)
            
            self._third_party_cookies_check = QCheckBox("Allow third-party cookies")
            self._third_party_cookies_check.setChecked(self._config.get("third_party_cookies", True))
            blocking_layout.addWidget(self._third_party_cookies_check)
            
            layout.addWidget(blocking_group)
            
            # Update frequency
            freq_group = QGroupBox("Updates")
            freq_layout = QVBoxLayout(freq_group)
            
            self._update_freq_spin = QSpinBox()
            self._update_freq_spin.setRange(1, 30)
            self._update_freq_spin.setValue(self._config.get("update_frequency", 3))
            freq_layout.addWidget(QLabel("Check for updates every (days):"))
            freq_layout.addWidget(self._update_freq_spin)
            
            layout.addWidget(freq_group)
            
            return widget
        
        def _create_injection_tab(self) -> QWidget:
            """Create the JavaScript/CSS injection tab."""
            widget = QWidget()
            layout = QVBoxLayout(widget)
            
            # Custom CSS
            css_group = QGroupBox("Custom CSS Injection")
            css_layout = QVBoxLayout(css_group)
            
            self._custom_css_edit = QTextEdit()
            self._custom_css_edit.setPlainText(self._config.get("custom_css", ""))
            self._custom_css_edit.setMaximumHeight(150)
            css_layout.addWidget(QLabel("Inject CSS:"))
            css_layout.addWidget(self._custom_css_edit)
            
            layout.addWidget(css_group)
            
            # Custom JS
            js_group = QGroupBox("Custom JavaScript Injection")
            js_layout = QVBoxLayout(js_group)
            
            self._custom_js_edit = QTextEdit()
            self._custom_js_edit.setPlainText(self._config.get("custom_js", ""))
            self._custom_js_edit.setMaximumHeight(150)
            js_layout.addWidget(QLabel("Inject JavaScript:"))
            js_layout.addWidget(self._custom_js_edit)
            
            layout.addWidget(js_group)
            
            # Reset buttons
            reset_layout = QHBoxLayout()
            self._reset_css_btn = QPushButton("Reset CSS")
            self._reset_css_btn.clicked.connect(self._reset_css)
            reset_layout.addWidget(self._reset_css_btn)
            
            self._reset_js_btn = QPushButton("Reset JS")
            self._reset_js_btn.clicked.connect(self._reset_js)
            reset_layout.addWidget(self._reset_js_btn)
            
            layout.addLayout(reset_layout)
            
            return widget
        
        def _create_about_tab(self) -> QWidget:
            """Create the about tab."""
            widget = QWidget()
            layout = QVBoxLayout(widget)
            
            layout.addWidget(QLabel(f"{APP_NAME} {VERSION}"))
            layout.addWidget(QLabel("Privacy-first, open-source AI assistant aggregator"))
            layout.addWidget(QLabel("Based on the Android AI Hub app by Silent Coder"))
            layout.addStretch()
            
            return widget
        
        def _reset_css(self) -> None:
            """Reset CSS to default."""
            self._custom_css_edit.clear()
        
        def _reset_js(self) -> None:
            """Reset JavaScript to default."""
            self._custom_js_edit.clear()
        
        def _manage_services(self) -> None:
            """Manage AI services."""
            QMessageBox.information(self, "Manage Services", 
                                 "Service management will be available in a future release.")
        
        def _add_service(self) -> None:
            """Add a new AI service."""
            QMessageBox.information(self, "Add Service", 
                                 "Service addition will be available in a future release.")
        
        def get_config(self) -> Dict[str, Any]:
            """Return the current configuration."""
            return self._config
    
    # -------------------------------------------------------------------
    # Main entry point
    # -------------------------------------------------------------------------
    
def main() -> None:
    """Main entry point for AI Hub."""
    # Initialize application
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setApplicationVersion(VERSION)
    org = QLocale.system().name()[:2].upper()
    app.setOrganizationName(ORG_NAME)
    
    # Load configuration
    config = load_config()
    
    # Create main window
    window = AiHubWindow(config)
    window.show()
    
    # Load settings on close
    def on_close():
        save_config(config)
    
    # Connect application about to quit
    app.aboutToQuit.connect(on_close)
    
    # Run application
    sys.exit(app.exec())


if __name__ == "__main__":
    main()