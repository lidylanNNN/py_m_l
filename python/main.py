"""
打飞机游戏 - 主入口文件
运行此文件启动游戏
"""

import pygame
import sys
from game.game import Game

def main():
    """游戏主函数"""
    # 初始化Pygame
    pygame.init()
    
    # 创建游戏实例
    game = Game()
    
    # 运行游戏
    game.run()
    
    # 退出游戏
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()






