"""
子弹类
"""

import pygame
import config

class Bullet:
    """子弹类"""
    
    def __init__(self, x, y):
        """
        初始化子弹
        :param x: 初始x坐标（子弹中心）
        :param y: 初始y坐标
        """
        self.x = x - config.BULLET_WIDTH // 2
        self.y = y
        self.width = config.BULLET_WIDTH
        self.height = config.BULLET_HEIGHT
        self.speed = config.BULLET_SPEED
        
        # 创建子弹的矩形（用于碰撞检测）
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        # 子弹颜色
        self.color = config.BULLET_COLOR
    
    def update(self):
        """更新子弹位置（向上移动）"""
        self.y -= self.speed
        
        # 更新矩形位置
        self.rect.x = self.x
        self.rect.y = self.y
    
    def draw(self, screen):
        """
        绘制子弹
        :param screen: 游戏屏幕
        """
        pygame.draw.rect(screen, self.color, self.rect)
        # 如果有图片，可以使用以下代码：
        # screen.blit(self.image, (self.x, self.y))
    
    def is_off_screen(self):
        """检查子弹是否离开屏幕"""
        return self.y + self.height < 0






