"""
敌机类
"""

import pygame
import random
import config

class Enemy:
    """敌机类"""
    
    def __init__(self, x, y):
        """
        初始化敌机
        :param x: 初始x坐标
        :param y: 初始y坐标
        """
        self.x = x
        self.y = y
        self.width = config.ENEMY_WIDTH
        self.height = config.ENEMY_HEIGHT
        self.speed = config.ENEMY_SPEED
        
        # 创建敌机的矩形（用于碰撞检测）
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        # 敌机颜色（如果没有图片，使用颜色代替）
        self.color = config.RED
    
    def update(self):
        """更新敌机位置（向下移动）"""
        self.y += self.speed
        
        # 更新矩形位置
        self.rect.x = self.x
        self.rect.y = self.y
    
    def draw(self, screen):
        """
        绘制敌机
        :param screen: 游戏屏幕
        """
        pygame.draw.rect(screen, self.color, self.rect)
        # 如果有图片，可以使用以下代码：
        # screen.blit(self.image, (self.x, self.y))
    
    def is_off_screen(self):
        """检查敌机是否离开屏幕"""
        return self.y > config.SCREEN_HEIGHT
    
    @staticmethod
    def spawn_random():
        """
        在屏幕顶部随机位置生成敌机
        :return: Enemy实例
        """
        x = random.randint(0, config.SCREEN_WIDTH - config.ENEMY_WIDTH)
        y = -config.ENEMY_HEIGHT  # 从屏幕上方开始
        return Enemy(x, y)






