# 简单贪吃蛇游戏（Python + pygame）

这是一个使用 **Python** 和 **pygame** 编写的简易贪吃蛇小游戏示例，代码全部集中在 `main.py` 中，方便学习和修改。

## 环境准备

1. 安装 Python（建议 3.9+，确保已经加入环境变量）。
2. 在当前工程目录下打开终端/命令行（即包含 `main.py` 的目录）。
3. （可选）创建并激活虚拟环境：

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux / macOS
   source venv/bin/activate
   ```

4. 安装依赖：

   ```bash
   pip install -r requirements.txt
   ```

## 运行游戏

在当前工程目录下执行：

```bash
python main.py
```

如果安装成功，会弹出一个窗口，即可开始游戏。

## 操作说明

- **方向键 ↑ ↓ ← →**：控制蛇的移动方向  
- 撞到边界或撞到自己身体，游戏结束，会显示得分。

## 代码结构简要说明

- `main.py`：主程序文件，包含：
  - 游戏窗口和网格配置
  - 蛇身、食物的坐标管理
  - 碰撞检测（撞墙、撞自己）
  - 分数统计与 Game Over 界面
- `requirements.txt`：依赖列表（当前仅 `pygame`）。

你可以在 `main.py` 中自行修改颜色、速度、地图大小等参数，做出自己的版本。👍

