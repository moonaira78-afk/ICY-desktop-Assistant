import html

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QFrame,
    QTextBrowser,
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QShortcut, QKeySequence

from core.ai_engine import AIEngine


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI Desktop Assistant")
        self.resize(1000, 680)
        self.setMinimumSize(850, 550)

        # Connect Groq AI
        try:
            self.ai = AIEngine()
            self.ai_ready = True
            print("ICY is connected to Groq AI!")

        except Exception as error:
            self.ai = None
            self.ai_ready = False
            print("Groq initialization error:", error)

        self.setup_ui()
        self.apply_styles()

        # Escape hides the window
        self.escape_shortcut = QShortcut(
            QKeySequence("Escape"), self
        )
        self.escape_shortcut.activated.connect(self.hide)

    def setup_ui(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Sidebar
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(300)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(20, 25, 20, 20)
        sidebar_layout.setSpacing(18)

        app_title = QLabel("ICY AI ASSISTANT")
        app_title.setObjectName("appTitle")

        app_subtitle = QLabel("Your personal companion")
        app_subtitle.setObjectName("subTitle")

        self.new_chat_button = QPushButton("+  New Chat")
        self.history_button = QPushButton("Conversation History")
        self.settings_button = QPushButton("Settings")

        self.new_chat_button.clicked.connect(self.new_chat)

        sidebar_layout.addWidget(app_title)
        sidebar_layout.addWidget(app_subtitle)
        sidebar_layout.addSpacing(25)
        sidebar_layout.addWidget(self.new_chat_button)
        sidebar_layout.addWidget(self.history_button)
        sidebar_layout.addStretch()
        sidebar_layout.addWidget(self.settings_button)

        # Main chat area
        chat_area = QWidget()
        chat_layout = QVBoxLayout(chat_area)
        chat_layout.setContentsMargins(30, 25, 30, 25)
        chat_layout.setSpacing(15)

        heading = QLabel("Your Personal AI Assistant")
        heading.setObjectName("heading")

        subtitle = QLabel(
            "A little space for all your big ideas."
        )
        subtitle.setObjectName("subTitle")

        self.chat_display = QTextBrowser()
        self.chat_display.setObjectName("chatDisplay")
        self.chat_display.setOpenExternalLinks(True)

        self.show_greeting()

        # Status message
        self.status_label = QLabel("")
        self.status_label.setObjectName("statusLabel")

        # Message input
        input_layout = QHBoxLayout()
        input_layout.setSpacing(12)

        self.message_input = QLineEdit()
        self.message_input.setPlaceholderText(
            "Ask ICY anything..."
        )
        self.message_input.returnPressed.connect(
            self.send_message
        )

        self.send_button = QPushButton("Send")
        self.send_button.clicked.connect(self.send_message)

        input_layout.addWidget(self.message_input)
        input_layout.addWidget(self.send_button)

        chat_layout.addWidget(heading)
        chat_layout.addWidget(subtitle)
        chat_layout.addWidget(self.chat_display, 1)
        chat_layout.addWidget(self.status_label)
        chat_layout.addLayout(input_layout)

        main_layout.addWidget(sidebar)
        main_layout.addWidget(chat_area)

        if not self.ai_ready:
            self.status_label.setText(
                "Groq could not start. Please check the terminal."
            )

    def show_greeting(self):

        self.chat_display.setHtml("""
        <div style="text-align:center; margin-top:55px;">
            <h1 style="color:#21151A;">
                Assalamualaikum!
            </h1>

            <p style="font-size:19px; color:#66565A;">
                I'm your personal AI assistant.
            </p>

            <p style="font-size:17px; color:#66565A;">
                How can I help you today?
            </p>
        </div>
        """)

    def send_message(self):

        message = self.message_input.text().strip()

        if not message:
            return

        if not self.ai_ready or self.ai is None:
            self.status_label.setText(
                "Groq is not connected. Check your API setup."
            )
            return

        self.message_input.clear()
        self.send_button.setEnabled(False)
        self.message_input.setEnabled(False)

        safe_message = html.escape(message)

        self.chat_display.append(
            f'<p style="color:#7A263A;">'
            f'<b>You:</b> {safe_message}</p>'
        )

        self.status_label.setText("ICY is thinking...")
        self.chat_display.repaint()

        try:
            answer = self.ai.ask_ai(message)

            safe_answer = html.escape(str(answer))
            safe_answer = safe_answer.replace("\n", "<br>")

            self.chat_display.append(
                f'<p style="color:#21151A;">'
                f'<b>ICY:</b><br>{safe_answer}</p>'
            )

            self.status_label.setText("")

        except Exception as error:

            print("Groq response error:", error)

            self.status_label.setText(
                f"Groq error: {error}"
            )

        finally:
            self.send_button.setEnabled(True)
            self.message_input.setEnabled(True)
            self.message_input.setFocus()

    def new_chat(self):

        self.show_greeting()
        self.status_label.setText("")

    def apply_styles(self):

        self.setStyleSheet("""
            QMainWindow {
                background-color: #FED7B8;
            }

            QWidget {
                color: #351B22;
                font-family: Segoe UI;
                font-size: 14px;
            }

            #sidebar {
                background-color: #641E32;
            }

            #appTitle {
                color: white;
                font-size: 23px;
                font-weight: bold;
            }

            #sidebar QLabel {
                color: white;
            }

            #heading {
                color: #351B22;
                font-size: 27px;
                font-weight: bold;
            }

            #subTitle {
                color: #70565A;
                font-size: 15px;
            }

            QPushButton {
                background-color: #F7E9E4;
                color: #641E32;
                border: none;
                border-radius: 13px;
                padding: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #FFFFFF;
            }

            QPushButton:disabled {
                background-color: #CDBFC0;
                color: #777777;
            }

            #chatDisplay {
                background-color: #FFFDFC;
                border: none;
                border-radius: 20px;
                padding: 20px;
                font-size: 15px;
            }

            QLineEdit {
                background-color: #FFFDFC;
                border: 2px solid #8A5260;
                border-radius: 15px;
                padding: 15px;
                color: #351B22;
                font-size: 15px;
            }

            #statusLabel {
                color: #641E32;
                font-size: 13px;
            }
        """)