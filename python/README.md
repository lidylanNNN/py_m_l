# 打飞机游戏 - Python学习项目

## 项目简介
这是一个使用Python和Pygame开发的打飞机游戏项目，适合Python初学者学习游戏开发。

## 项目结构
```
python/
├── README.md                 # 项目说明文档
├── requirements.txt          # 项目依赖
├── config.py                # 游戏配置文件
├── main.py                  # 游戏主入口
├── game/                    # 游戏核心模块
│   ├── __init__.py
│   ├── player.py            # 玩家飞机类
│   ├── enemy.py             # 敌机类
│   ├── bullet.py            # 子弹类
│   ├── game.py              # 游戏主逻辑
│   └── utils.py             # 工具函数
├── assets/                   # 游戏资源文件夹
│   ├── images/              # 图片资源
│   │   ├── player.png       # 玩家飞机图片
│   │   ├── enemy.png        # 敌机图片
│   │   └── bullet.png       # 子弹图片
│   └── sounds/              # 音效资源
│       ├── shoot.wav        # 射击音效
│       └── explosion.wav   # 爆炸音效
└── docs/                    # 文档文件夹
    └── development.md       # 开发笔记
```

## 安装步骤

1. 安装Python（推荐3.8+版本）

2. 安装依赖包：
```bash
pip install -r requirements.txt
```

   **注意**：如果在Windows上安装pygame遇到问题（如需要编译工具），请查看 [INSTALL.md](INSTALL.md) 获取详细的安装指南和解决方案。

3. 运行游戏：
```bash
python main.py
```

## 游戏操作

- **方向键** 或 **WASD**：控制飞机移动
- **空格键**：发射子弹
- **ESC**：退出游戏

## 开发计划

### 第一阶段：基础框架
- [x] 项目结构搭建
- [ ] 游戏窗口创建
- [ ] 玩家飞机显示和控制
- [ ] 基础移动功能

### 第二阶段：核心功能
- [ ] 子弹系统
- [ ] 敌机生成和移动
- [ ] 碰撞检测
- [ ] 分数系统

### 第三阶段：优化完善
- [ ] 音效添加
- [ ] 游戏界面美化
- [ ] 难度递增
- [ ] 游戏结束和重新开始

## 学习要点

通过这个项目，你将学习到：
1. Python面向对象编程
2. Pygame游戏开发基础
3. 游戏循环和事件处理
4. 碰撞检测算法
5. 游戏状态管理
6. 资源管理和加载

## 参考资料

- [Pygame官方文档](https://www.pygame.org/docs/)
- [Python官方文档](https://docs.python.org/zh-cn/3/)

## 许可证

本项目仅用于学习目的。

