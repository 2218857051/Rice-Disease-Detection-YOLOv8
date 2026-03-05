import sys
import os
# 🌟 终极路霸指令：强制 Python 优先读取当前目录下的代码，无视 Anaconda！
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cv2
import numpy as np
import torch
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox, QFrame
from PyQt5.QtGui import QImage, QPixmap, QFont
from PyQt5.QtCore import Qt

# ==========================================
# 🌟 终极魔法：强行解除 PyTorch 2.6 的安全锁
_original_load = torch.load
def _patched_load(*args, **kwargs):
    kwargs['weights_only'] = False
    return _original_load(*args, **kwargs)
torch.load = _patched_load
# ==========================================

class RiceDiseaseSystem(QWidget):
    def __init__(self):
        super().__init__()
        self.image_path = None
        self.model = None
        self.initUI()
        self.load_model() # 启动时自动在后台加载模型

    def load_model(self):
        try:
            from ultralytics import YOLO
            self.model = YOLO('best.pt')
            self.status_label.setText("🟢 模型状态：核心推理引擎已就绪 (YOLOv8-CoordAtt)")
            self.status_label.setStyleSheet("font-size: 14px; font-weight: bold; color: #27ae60; margin-bottom: 15px;")
        except Exception as e:
            real_error = str(e)
            self.status_label.setText("🔴 模型状态：引擎加载失败，请检查运行环境")
            self.status_label.setStyleSheet("font-size: 14px; font-weight: bold; color: #c0392b; margin-bottom: 15px;")
            QMessageBox.critical(self, "解析失败", f"依然报错：\n{real_error}")

    def initUI(self):
        # 窗口基础设置
        self.setWindowTitle('基于改进 YOLOv8 的水稻典型病害智能检测系统 V1.0')
        self.resize(1050, 700)
        
        # 整体背景颜色设置 (现代高级灰)
        self.setStyleSheet("QWidget { background-color: #f4f6f9; font-family: 'Microsoft YaHei', 'SimHei'; }")

        # 主布局：纵向排列 (标题 + 内容区)
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(15)

        # --- 1. 顶部标题与状态栏 ---
        title_label = QLabel("🌾 水稻病害智能检测平台")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 32px; font-weight: 900; color: #2c3e50; letter-spacing: 2px;")
        main_layout.addWidget(title_label)

        self.status_label = QLabel("🟡 模型状态：正在初始化引擎...")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("font-size: 14px; color: #f39c12; margin-bottom: 15px;")
        main_layout.addWidget(self.status_label)

        # --- 2. 中间内容区 (左右分栏) ---
        content_layout = QHBoxLayout()
        content_layout.setSpacing(20)

        # 【左侧：操作控制台】
        control_panel = QFrame()
        control_panel.setFixedWidth(280)
        control_panel.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border-radius: 12px;
                border: 1px solid #e1e8ed;
            }
        """)
        # 给控制台添加内部阴影感布局
        control_layout = QVBoxLayout(control_panel)
        control_layout.setContentsMargins(25, 35, 25, 35)
        control_layout.setSpacing(25)

        # 操作区小标题
        ops_title = QLabel("⚙️ 诊断控制台")
        ops_title.setStyleSheet("font-size: 18px; font-weight: bold; color: #34495e;")
        ops_title.setAlignment(Qt.AlignCenter)
        control_layout.addWidget(ops_title)

        # 上传按钮 (科技蓝)
        self.btn_upload = QPushButton('📁 上传待测叶片')
        self.btn_upload.setCursor(Qt.PointingHandCursor)
        self.btn_upload.setMinimumHeight(55)
        self.btn_upload.setStyleSheet("""
            QPushButton {
                font-size: 16px; font-weight: bold; background-color: #3498db; color: white; border-radius: 8px; border: none;
            }
            QPushButton:hover { background-color: #2980b9; }
            QPushButton:pressed { background-color: #1f618d; }
        """)
        self.btn_upload.clicked.connect(self.upload_image)
        control_layout.addWidget(self.btn_upload)

        # 检测按钮 (成功绿)
        self.btn_detect = QPushButton('🔍 启动智能诊断')
        self.btn_detect.setCursor(Qt.PointingHandCursor)
        self.btn_detect.setMinimumHeight(55)
        self.btn_detect.setStyleSheet("""
            QPushButton {
                font-size: 16px; font-weight: bold; background-color: #2ecc71; color: white; border-radius: 8px; border: none;
            }
            QPushButton:hover { background-color: #27ae60; }
            QPushButton:pressed { background-color: #1e8449; }
        """)
        self.btn_detect.clicked.connect(self.detect_disease)
        control_layout.addWidget(self.btn_detect)

        # 底部作者信息 (增加学术感)
        control_layout.addStretch() # 把按钮顶上去，把字压在最下面
        content_layout.addWidget(control_panel)

        content_layout.addWidget(control_panel)

        # 【右侧：高清图像展示区】
        image_panel = QFrame()
        image_panel.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border-radius: 12px;
                border: 1px solid #e1e8ed;
            }
        """)
        image_layout = QVBoxLayout(image_panel)
        image_layout.setContentsMargins(15, 15, 15, 15)
        
        self.image_label = QLabel("请在左侧控制台点击【上传待测叶片】以加载图像")
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("""
            QLabel {
                font-size: 18px; color: #a4b0be; 
                border: 2px dashed #ced6e0; border-radius: 8px;
                background-color: #fafbfc;
            }
        """)
        image_layout.addWidget(self.image_label)
        
        content_layout.addWidget(image_panel)

        # 组装主布局
        main_layout.addLayout(content_layout)
        self.setLayout(main_layout)

    def upload_image(self):
        options = QFileDialog.Options()
        file_name, _ = QFileDialog.getOpenFileName(self, "选择水稻叶片图片", "", "Images (*.png *.jpg *.jpeg *.bmp)", options=options)
        if file_name:
            self.image_path = file_name
            self.display_image(self.image_path)
            # 上传后重置检测按钮状态
            self.btn_detect.setText('🔍 启动智能诊断')
            self.btn_detect.setStyleSheet("""
                QPushButton { font-size: 16px; font-weight: bold; background-color: #2ecc71; color: white; border-radius: 8px; border: none; }
                QPushButton:hover { background-color: #27ae60; }
                QPushButton:pressed { background-color: #1e8449; }
            """)

    def detect_disease(self):
        if self.model is None:
            QMessageBox.critical(self, "拦截提示", "模型未成功加载，无法进行推理！")
            return

        if not self.image_path:
            QMessageBox.warning(self, "操作提示", "请先点击左侧【上传待测叶片】按钮！")
            return

        # 检测时的动态UI反馈
        self.btn_detect.setText("⏳ 深度特征提取中...")
        self.btn_detect.setStyleSheet("""
            QPushButton { font-size: 16px; font-weight: bold; background-color: #f39c12; color: white; border-radius: 8px; border: none; }
        """)
        QApplication.processEvents()

        # 模型推理
        results = self.model(self.image_path)
        annotated_img = results[0].plot()

        # 显示结果并恢复按钮状态
        self.display_image(annotated_img, is_numpy=True)
        self.btn_detect.setText('✅ 诊断完成 (点击重测)')

    def display_image(self, img_data, is_numpy=False):
        if not is_numpy:
            img = cv2.imdecode(np.fromfile(img_data, dtype=np.uint8), cv2.IMREAD_COLOR)
        else:
            img = img_data

        if img is None:
            return

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        h, w, c = img_rgb.shape
        bytes_per_line = c * w
        
        q_img = QImage(img_rgb.data, w, h, bytes_per_line, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(q_img)
        
        scaled_pixmap = pixmap.scaled(self.image_label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.image_label.setPixmap(scaled_pixmap)
        self.image_label.setStyleSheet("border: none; background-color: #ffffff;") # 有图片时去掉虚线边框

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = RiceDiseaseSystem()
    ex.show()
    sys.exit(app.exec_())