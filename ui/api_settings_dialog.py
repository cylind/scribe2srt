# -*- coding: utf-8 -*-

"""
ElevenLabs API Key 设置对话框。
"""

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QLineEdit, QLabel, QDialogButtonBox, QCheckBox
)


class ApiSettingsDialog(QDialog):
    """用于填写 ElevenLabs API Key 的对话框。"""

    def __init__(self, current_api_key: str = "", parent=None):
        super().__init__(parent)
        self.setWindowTitle("API 设置")
        self.setMinimumWidth(480)

        main_layout = QVBoxLayout()

        hint = QLabel(
            "ElevenLabs Speech-to-Text 现在必须使用 API Key 认证（官方已关闭匿名调用，"
            "不填 Key 会返回 401 Unauthorized）。\n"
            "获取地址：https://elevenlabs.io/app/settings/api-keys\n"
            "也可以设置环境变量 ELEVENLABS_API_KEY（界面里填写的 Key 优先）。"
        )
        hint.setWordWrap(True)
        main_layout.addWidget(hint)

        form_layout = QFormLayout()
        self.api_key_edit = QLineEdit(current_api_key or "")
        self.api_key_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.api_key_edit.setPlaceholderText("粘贴你的 ElevenLabs API Key")
        form_layout.addRow("API Key:", self.api_key_edit)
        main_layout.addLayout(form_layout)

        self.show_key_checkbox = QCheckBox("显示密钥")
        self.show_key_checkbox.toggled.connect(self._toggle_key_visibility)
        main_layout.addWidget(self.show_key_checkbox)

        note = QLabel("注意：Key 会以明文保存在程序目录的 settings.json 中，请勿把该文件上传或分享。")
        note.setWordWrap(True)
        main_layout.addWidget(note)

        button_box = QDialogButtonBox()
        self.save_button = button_box.addButton("保存", QDialogButtonBox.ButtonRole.AcceptRole)
        self.cancel_button = button_box.addButton("取消", QDialogButtonBox.ButtonRole.RejectRole)
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        main_layout.addWidget(button_box)

        self.setLayout(main_layout)

    def _toggle_key_visibility(self, checked: bool):
        self.api_key_edit.setEchoMode(
            QLineEdit.EchoMode.Normal if checked else QLineEdit.EchoMode.Password
        )

    def get_api_key(self) -> str:
        return self.api_key_edit.text().strip()
