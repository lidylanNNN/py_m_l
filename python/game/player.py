"""
玩家飞机类
"""

import pygame
import config

class Player:
    """玩家飞机类"""
    
    def __init__(self, x, y):
        """
        初始化玩家飞机
        :param x: 初始x坐标
        :param y: 初始y坐标
        """
        self.x = x
        self.y = y
        self.width = config.PLAYER_WIDTH
        self.height = config.PLAYER_HEIGHT
        self.speed = config.PLAYER_SPEED
        
        # 创建玩家飞机的矩形（用于碰撞检测）
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        # 玩家飞机颜色（如果没有图片，使用颜色代替）
        self.color = config.BLUE
        
    def update(self, keys):
        """
        更新玩家位置
        :param keys: 键盘按键状态
        """
        # 处理左右移动
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
            
        # 处理上下移动
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed
        
        # 限制玩家在屏幕内
        self.x = max(0, min(self.x, config.SCREEN_WIDTH - self.width))
        self.y = max(0, min(self.y, config.SCREEN_HEIGHT - self.height))
        
        # 更新矩形位置
        self.rect.x = self.x
        self.rect.y = self.y
    
    def draw(self, screen):
        """
        绘制玩家飞机
        :param screen: 游戏屏幕
        """
        pygame.draw.rect(screen, self.color, self.rect)
        # 如果有图片，可以使用以下代码：
        # screen.blit(self.image, (self.x, self.y))
    
    def get_center_x(self):
        """获取玩家飞机的中心x坐标"""
        return self.x + self.width // 2
    
    def get_center_y(self):
        """获取玩家飞机的中心y坐标"""
        return self.y + self.height // 2






