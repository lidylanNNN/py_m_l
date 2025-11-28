"""
游戏主逻辑类
"""

import pygame
import sys
import config
from game.player import Player
from game.enemy import Enemy
from game.bullet import Bullet
from game.utils import draw_text, check_collision

class Game:
    """游戏主类"""
    
    def __init__(self):
        """初始化游戏"""
        # 初始化Pygame
        pygame.init()
        
        # 创建游戏窗口
        self.screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        pygame.display.set_caption(config.GAME_TITLE)
        
        # 创建时钟对象（控制帧率）
        self.clock = pygame.time.Clock()
        
        # 游戏状态
        self.running = True
        self.game_over = False
        self.score = 0
        
        # 创建玩家
        player_x = config.SCREEN_WIDTH // 2 - config.PLAYER_WIDTH // 2
        player_y = config.SCREEN_HEIGHT - config.PLAYER_HEIGHT - 20
        self.player = Player(player_x, player_y)
        
        # 游戏对象列表
        self.bullets = []
        self.enemies = []
        
        # 敌机生成计数器
        self.enemy_spawn_counter = 0
        
        # 子弹发射冷却
        self.bullet_cooldown = 0
        self.bullet_cooldown_max = 10  # 每10帧可以发射一次子弹
    
    def handle_events(self):
        """处理游戏事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r and self.game_over:
                    # 重新开始游戏
                    self.restart()
    
    def update(self):
        """更新游戏状态"""
        if self.game_over:
            return
        
        # 获取键盘按键状态
        keys = pygame.key.get_pressed()
        
        # 更新玩家
        self.player.update(keys)
        
        # 处理子弹发射
        if keys[pygame.K_SPACE] and self.bullet_cooldown <= 0:
            bullet_x = self.player.get_center_x()
            bullet_y = self.player.y
            self.bullets.append(Bullet(bullet_x, bullet_y))
            self.bullet_cooldown = self.bullet_cooldown_max
        
        # 更新子弹冷却
        if self.bullet_cooldown > 0:
            self.bullet_cooldown -= 1
        
        # 更新所有子弹
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.is_off_screen():
                self.bullets.remove(bullet)
        
        # 生成敌机
        self.enemy_spawn_counter += 1
        if self.enemy_spawn_counter >= config.ENEMY_SPAWN_RATE:
            self.enemies.append(Enemy.spawn_random())
            self.enemy_spawn_counter = 0
        
        # 更新所有敌机
        for enemy in self.enemies[:]:
            enemy.update()
            if enemy.is_off_screen():
                self.enemies.remove(enemy)
        
        # 碰撞检测：子弹和敌机
        for bullet in self.bullets[:]:
            for enemy in self.enemies[:]:
                if check_collision(bullet.rect, enemy.rect):
                    # 子弹击中敌机
                    self.bullets.remove(bullet)
                    self.enemies.remove(enemy)
                    self.score += config.SCORE_PER_ENEMY
                    break
        
        # 碰撞检测：玩家和敌机
        for enemy in self.enemies[:]:
            if check_collision(self.player.rect, enemy.rect):
                # 玩家被撞，游戏结束
                self.game_over = True
                break
    
    def draw(self):
        """绘制游戏画面"""
        # 清空屏幕（填充黑色）
        self.screen.fill(config.BLACK)
        
        if not self.game_over:
            # 绘制玩家
            self.player.draw(self.screen)
            
            # 绘制所有子弹
            for bullet in self.bullets:
                bullet.draw(self.screen)
            
            # 绘制所有敌机
            for enemy in self.enemies:
                enemy.draw(self.screen)
            
            # 绘制分数
            draw_text(self.screen, f"分数: {self.score}", 36, 
                     config.SCREEN_WIDTH // 2, 30)
        else:
            # 游戏结束画面
            draw_text(self.screen, "游戏结束!", 64, 
                     config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 - 50)
            draw_text(self.screen, f"最终分数: {self.score}", 48, 
                     config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2)
            draw_text(self.screen, "按 R 重新开始", 36, 
                     config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 + 50)
        
        # 更新显示
        pygame.display.flip()
    
    def restart(self):
        """重新开始游戏"""
        self.game_over = False
        self.score = 0
        self.bullets = []
        self.enemies = []
        self.enemy_spawn_counter = 0
        self.bullet_cooldown = 0
        
        # 重置玩家位置
        player_x = config.SCREEN_WIDTH // 2 - config.PLAYER_WIDTH // 2
        player_y = config.SCREEN_HEIGHT - config.PLAYER_HEIGHT - 20
        self.player = Player(player_x, player_y)
    
    def run(self):
        """运行游戏主循环"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(config.FPS)  # 控制帧率






