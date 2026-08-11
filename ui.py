# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainwin.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDateTimeEdit, QFrame, QHBoxLayout,
    QLabel, QMainWindow, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QStackedWidget, QVBoxLayout,
    QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        MainWindow.setAutoFillBackground(False)
        MainWindow.setStyleSheet(u"QMainWindow {\n"
"    background-color: white;\n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_2 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.startPage = QWidget()
        self.startPage.setObjectName(u"startPage")
        self.verticalLayout_2 = QVBoxLayout(self.startPage)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.startFrame = QFrame(self.startPage)
        self.startFrame.setObjectName(u"startFrame")
        self.startFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.startFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.startFrame)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.dateTimeFrame = QFrame(self.startFrame)
        self.dateTimeFrame.setObjectName(u"dateTimeFrame")
        self.dateTimeFrame.setMinimumSize(QSize(30, 60))
        self.dateTimeFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.dateTimeFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.dateTimeFrame)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label = QLabel(self.dateTimeFrame)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(20, 30))
        self.label.setMaximumSize(QSize(55, 60))
        self.label.setPixmap(QPixmap(u":/img/img/3k-logo.png"))
        self.label.setScaledContents(True)

        self.horizontalLayout.addWidget(self.label)

        self.dateTimeLabel = QLabel(self.dateTimeFrame)
        self.dateTimeLabel.setObjectName(u"dateTimeLabel")
        font = QFont()
        font.setPointSize(25)
        font.setBold(True)
        self.dateTimeLabel.setFont(font)
        self.dateTimeLabel.setStyleSheet(u"color: rgb(4, 51, 255);")
        self.dateTimeLabel.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout.addWidget(self.dateTimeLabel)

        self.showTimeSettingsBtn = QPushButton(self.dateTimeFrame)
        self.showTimeSettingsBtn.setObjectName(u"showTimeSettingsBtn")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.showTimeSettingsBtn.sizePolicy().hasHeightForWidth())
        self.showTimeSettingsBtn.setSizePolicy(sizePolicy)
        self.showTimeSettingsBtn.setMinimumSize(QSize(90, 30))
        self.showTimeSettingsBtn.setMaximumSize(QSize(90, 30))
        self.showTimeSettingsBtn.setStyleSheet(u"")
        self.showTimeSettingsBtn.setCheckable(False)
        self.showTimeSettingsBtn.setFlat(False)

        self.horizontalLayout.addWidget(self.showTimeSettingsBtn)

        self.dateTimeEdit = QDateTimeEdit(self.dateTimeFrame)
        self.dateTimeEdit.setObjectName(u"dateTimeEdit")
        self.dateTimeEdit.setMinimumSize(QSize(150, 45))
        font1 = QFont()
        font1.setPointSize(16)
        self.dateTimeEdit.setFont(font1)
        self.dateTimeEdit.setDate(QDate(2026, 1, 1))
        self.dateTimeEdit.setMinimumDateTime(QDateTime(QDate(2026, 1, 1), QTime(0, 0, 54)))
        self.dateTimeEdit.setMaximumDate(QDate(9999, 12, 30))
        self.dateTimeEdit.setMinimumDate(QDate(2026, 1, 1))
        self.dateTimeEdit.setMinimumTime(QTime(0, 0, 54))
        self.dateTimeEdit.setCalendarPopup(False)

        self.horizontalLayout.addWidget(self.dateTimeEdit)

        self.okBtn = QPushButton(self.dateTimeFrame)
        self.okBtn.setObjectName(u"okBtn")
        sizePolicy.setHeightForWidth(self.okBtn.sizePolicy().hasHeightForWidth())
        self.okBtn.setSizePolicy(sizePolicy)
        self.okBtn.setMinimumSize(QSize(90, 30))
        self.okBtn.setMaximumSize(QSize(90, 30))
        self.okBtn.setStyleSheet(u"")
        self.okBtn.setCheckable(False)
        self.okBtn.setFlat(False)

        self.horizontalLayout.addWidget(self.okBtn)

        self.cancelBtn = QPushButton(self.dateTimeFrame)
        self.cancelBtn.setObjectName(u"cancelBtn")
        sizePolicy.setHeightForWidth(self.cancelBtn.sizePolicy().hasHeightForWidth())
        self.cancelBtn.setSizePolicy(sizePolicy)
        self.cancelBtn.setMinimumSize(QSize(90, 30))
        self.cancelBtn.setMaximumSize(QSize(90, 30))
        self.cancelBtn.setStyleSheet(u"")
        self.cancelBtn.setCheckable(False)
        self.cancelBtn.setFlat(False)

        self.horizontalLayout.addWidget(self.cancelBtn)


        self.verticalLayout_5.addWidget(self.dateTimeFrame)

        self.startFrameSpacer1 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.startFrameSpacer1)

        self.jokeFrame = QFrame(self.startFrame)
        self.jokeFrame.setObjectName(u"jokeFrame")
        self.jokeFrame.setMinimumSize(QSize(0, 300))
        self.jokeFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.jokeFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.jokeFrame)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.jokeImageFrame = QFrame(self.jokeFrame)
        self.jokeImageFrame.setObjectName(u"jokeImageFrame")
        self.jokeImageFrame.setMaximumSize(QSize(130, 16777215))
        self.jokeImageFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.jokeImageFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.jokeImageFrame)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.imageSpacer1 = QSpacerItem(20, 62, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.imageSpacer1)

        self.jokeIcon = QLabel(self.jokeImageFrame)
        self.jokeIcon.setObjectName(u"jokeIcon")
        self.jokeIcon.setMaximumSize(QSize(16777215, 100))
        font2 = QFont()
        font2.setPointSize(60)
        self.jokeIcon.setFont(font2)
        self.jokeIcon.setScaledContents(True)
        self.jokeIcon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.jokeIcon)

        self.imageSpacer2 = QSpacerItem(20, 62, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.imageSpacer2)


        self.horizontalLayout_3.addWidget(self.jokeImageFrame)

        self.scrollArea = QScrollArea(self.jokeFrame)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 584, 274))
        self.verticalLayout_3 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.jokeLabel = QLabel(self.scrollAreaWidgetContents)
        self.jokeLabel.setObjectName(u"jokeLabel")
        self.jokeLabel.setFont(font1)
        self.jokeLabel.setTextFormat(Qt.TextFormat.RichText)
        self.jokeLabel.setWordWrap(True)

        self.verticalLayout_3.addWidget(self.jokeLabel)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.horizontalLayout_3.addWidget(self.scrollArea)


        self.verticalLayout_5.addWidget(self.jokeFrame)

        self.startFrameSpacer2 = QSpacerItem(20, 24, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.startFrameSpacer2)

        self.navButtonsFrame = QFrame(self.startFrame)
        self.navButtonsFrame.setObjectName(u"navButtonsFrame")
        self.navButtonsFrame.setMinimumSize(QSize(0, 50))
        self.navButtonsFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.navButtonsFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.navButtonsFrame)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.navFrameSpacer1 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.navFrameSpacer1)

        self.nextBtn = QPushButton(self.navButtonsFrame)
        self.nextBtn.setObjectName(u"nextBtn")
        sizePolicy.setHeightForWidth(self.nextBtn.sizePolicy().hasHeightForWidth())
        self.nextBtn.setSizePolicy(sizePolicy)
        self.nextBtn.setMinimumSize(QSize(90, 35))
        self.nextBtn.setMaximumSize(QSize(90, 70))
        self.nextBtn.setStyleSheet(u"")
        self.nextBtn.setCheckable(False)
        self.nextBtn.setFlat(False)

        self.horizontalLayout_5.addWidget(self.nextBtn)

        self.navFrameSpacer2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.navFrameSpacer2)


        self.verticalLayout_5.addWidget(self.navButtonsFrame)


        self.verticalLayout_2.addWidget(self.startFrame)

        self.stackedWidget.addWidget(self.startPage)

        self.horizontalLayout_2.addWidget(self.stackedWidget)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Joke of the Day", None))
        self.label.setText("")
        self.dateTimeLabel.setText(QCoreApplication.translate("MainWindow", u"Date and Time", None))
        self.showTimeSettingsBtn.setText(QCoreApplication.translate("MainWindow", u"\U0001f570\U0000fe0f Set time", None))
        self.dateTimeEdit.setDisplayFormat(QCoreApplication.translate("MainWindow", u"dd-MM-yyyy HH:mm", None))
        self.okBtn.setText(QCoreApplication.translate("MainWindow", u"\u2611\ufe0f OK", None))
        self.cancelBtn.setText(QCoreApplication.translate("MainWindow", u"\u274c Cancel", None))
        self.jokeIcon.setText(QCoreApplication.translate("MainWindow", u"\U0001f923", None))
        self.jokeLabel.setText(QCoreApplication.translate("MainWindow", u"Joke of the day", None))
        self.nextBtn.setText(QCoreApplication.translate("MainWindow", u"Next \u27a1\ufe0f", None))
    # retranslateUi

