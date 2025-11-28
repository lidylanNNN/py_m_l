"""
工具函数
"""

import pygame
import config

def load_image(path):
    """
    加载图片资源
    :param path: 图片路径
    :return: 图片Surface对象
    """
    try:
        image = pygame.image.load(path)
        return image.convert_alpha()
    except pygame.error as e:
        print(f"无法加载图片 {path}: {e}")
        return None

def load_sound(path):
    """
    加载音效资源
    :param path: 音效路径
    :return: Sound对象
    """
    try:
        sound = pygame.mixer.Sound(path)
        return sound
    except pygame.error as e:
        print(f"无法加载音效 {path}: {e}")
        return None

def draw_text(screen, text, size, x, y, color=config.WHITE):
    """
    在屏幕上绘制文字
    :param screen: 游戏屏幕
    :param text: 要显示的文本
    :param size: 字体大小
    :param x: x坐标
    :param y: y坐标
    :param color: 文字颜色
    """
    font = pygame.font.Font(None, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.center = (x, y)
    screen.blit(text_surface, text_rect)

def check_collision(rect1, rect2):
    """
    检查两个矩形是否碰撞
    :param rect1: 第一个矩形
    :param rect2: 第二个矩形
    :return: 是否碰撞
    """
    return rect1.colliderect(rect2)






