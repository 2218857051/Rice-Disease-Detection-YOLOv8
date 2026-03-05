🌾 基于改进 YOLOv8 的水稻典型病害智能检测系统
![Python](https://img.shields.io/badge/Python-3.9-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-ee4c2c.svg)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Modified-brightgreen)
![PyQt5](https://img.shields.io/badge/GUI-PyQt5-ff69b4.svg)

 📖 项目简介
本项目是一个完整的水稻病害智能检测解决方案，包含底层深度学习算法与前端可视化界面。
针对水稻病害（如病斑微小、边缘模糊、背景复杂）的特点，本项目以极其轻量化的 `YOLOv8n` 为基线模型进行深度优化，创新性地引入了 CoordAtt (Coordinate Attention, 协调注意力机制)。在几乎不增加计算量的前提下，有效提升了模型对微小不规则病斑的特征提取能力。
前端采用 `PyQt5` 开发了现代化的交互式界面，支持一键上传与极速诊断，极大降低了农业病害检测的使用门槛。
🦠 支持检测的类别 (Classes)
模型目前支持检测以下 4 种水稻叶片状态：
1. `Bacterial_Blight` (白叶枯病)
2. `Brown_Spot` (褐斑病)
3. `Rice_Blast` (稻瘟病)
4. `Healthy-Plant` (健康叶片)

✨ 核心亮点 (Key Features)
算法级魔改 (Algorithm Innovation)：修改了 YOLOv8 的底层源码，在网络特定层嵌入 CoordAtt 机制，精准捕获跨通道的位置与方向信息。

极致轻量化 (Ultra-Lightweight)：权重文件仅 6.1 MB，参数量约 300万，不仅能在高性能显卡上训练，还能在普通轻薄本的 CPU 上实现毫秒级实时推理。

开箱即用的 UI (Ready-to-Use GUI)：配备了专业级的桌面端可视化操作界面，包含状态指示灯、动态反馈等产品级交互体验。

 🚀 快速开始 (Quick Start)
 1. 环境准备
推荐使用 Anaconda 创建纯净的虚拟环境：
```bash
conda create -n rice_gui python=3.9 -y
conda activate rice_gui
 2. 克隆项目 & 安装依赖

1. 克隆本项目到本地


2. 安装所需依赖库 (推荐使用清华源加速)
pip install ultralytics PyQt5 opencv-python py-cpuinfo pandas -i [https://pypi.tuna.tsinghua.edu.cn/simple](https://pypi.tuna.tsinghua.edu.cn/simple)
 3. 一键启动系统
在项目根目录下直接运行主程序：
bash
python main.py

📂 目录结构说明 (Directory Structure)
Rice_Disease_System/
│
├── ultralytics/       # ⚠️ [核心] 经过魔改的 YOLOv8 源码目录 (内含 CoordAtt 注意力层)，程序会优先读取此目录
├── test_images/       # 测试图片集，存放用于展示的几种典型病害图片
├── best.pt            # 训练好的最优模型权重文件 (YOLOv8n + CoordAtt)
├── main.py            # PyQt5 可视化前端主程序
├── requirements.txt   # 项目环境依赖清单
└── README.md          # 项目说明文档
> ⚠️ 重要提示：** 请勿随意使用 `pip update ultralytics` 更新官方库，本系统依赖当前目录下的 `ultralytics` 文件夹内的魔改代码来解析模型中的 `CoordAtt` 结构。

 📸 系统运行
<img width="1067" height="720" alt="ee232dedd00ced7502fc821bd6710315" src="https://github.com/user-attachments/assets/93f7011f-d054-43b3-8de1-1a491705a1c0" />
