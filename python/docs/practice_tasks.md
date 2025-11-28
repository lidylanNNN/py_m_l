# 打飞机游戏 - 实践任务清单

## 🎯 任务说明

这些任务按照难度递增排列，每个任务都有详细步骤。完成一个任务后再进行下一个。

---

## 📋 初级任务（理解基础）

### 任务 1：修改玩家颜色

**目标：** 改变玩家飞机的颜色

**步骤：**
1. 打开 `game/player.py`
2. 找到 `self.color = config.BLUE`
3. 改成 `self.color = config.RED`（或其他颜色）
4. 运行游戏，看看玩家是否变成红色

**预期结果：** 玩家飞机变成红色

**扩展：** 尝试其他颜色，如绿色、黄色、紫色

---

### 任务 2：修改玩家大小

**目标：** 改变玩家飞机的大小

**步骤：**
1. 打开 `config.py`
2. 找到 `PLAYER_WIDTH = 50` 和 `PLAYER_HEIGHT = 50`
3. 改成 `PLAYER_WIDTH = 80` 和 `PLAYER_HEIGHT = 80`
4. 运行游戏，看看玩家是否变大

**预期结果：** 玩家飞机变大

**扩展：** 尝试不同的大小组合

---

### 任务 3：修改玩家速度

**目标：** 改变玩家移动速度

**步骤：**
1. 打开 `config.py`
2. 找到 `PLAYER_SPEED = 5`
3. 改成 `PLAYER_SPEED = 10`
4. 运行游戏，看看玩家是否移动更快

**预期结果：** 玩家移动速度变快

**扩展：** 尝试不同的速度值，找到最舒服的速度

---

### 任务 4：修改子弹速度

**目标：** 改变子弹飞行速度

**步骤：**
1. 打开 `config.py`
2. 找到 `BULLET_SPEED = 10`
3. 改成 `BULLET_SPEED = 20`
4. 运行游戏，看看子弹是否飞得更快

**预期结果：** 子弹飞行速度变快

---

### 任务 5：修改敌机生成频率

**目标：** 改变敌机出现的频率

**步骤：**
1. 打开 `config.py`
2. 找到 `ENEMY_SPAWN_RATE = 60`
3. 改成 `ENEMY_SPAWN_RATE = 30`（更频繁）
4. 运行游戏，看看敌机是否出现更频繁

**预期结果：** 敌机出现更频繁

**扩展：** 尝试不同的值，找到合适的难度

---

## 📋 中级任务（添加功能）

### 任务 6：添加生命值系统

**目标：** 玩家有 3 条生命，被撞后减少

**详细步骤：**

1. **在 `config.py` 中添加：**
   ```python
   PLAYER_LIVES = 3
   ```

2. **在 `game/game.py` 的 `__init__` 方法中添加：**
   ```python
   self.lives = config.PLAYER_LIVES
   ```

3. **找到碰撞检测代码（在 `update()` 方法中），修改为：**
   ```python
   # 碰撞检测：玩家和敌机
   for enemy in self.enemies[:]:
       if check_collision(self.player.rect, enemy.rect):
           # 玩家被撞
           self.enemies.remove(enemy)
           self.lives -= 1  # 减少生命
           if self.lives <= 0:
               self.game_over = True
           break
   ```

4. **在 `draw()` 方法中添加生命值显示：**
   ```python
   # 绘制生命值
   draw_text(self.screen, f"生命: {self.lives}", 36, 
             config.SCREEN_WIDTH - 100, 30, config.WHITE)
   ```

**预期结果：** 
- 玩家有 3 条生命
- 被撞后生命减少
- 生命为 0 时游戏结束
- 屏幕右上角显示生命值

**测试：**
- 故意被撞，观察生命值是否减少
- 生命为 0 时是否游戏结束

---

### 任务 7：添加暂停功能

**目标：** 按 P 键暂停/继续游戏

**详细步骤：**

1. **在 `game/game.py` 的 `__init__` 方法中添加：**
   ```python
   self.paused = False
   ```

2. **在 `handle_events()` 方法中添加：**
   ```python
   elif event.type == pygame.KEYDOWN:
       if event.key == pygame.K_p:  # P 键
           self.paused = not self.paused  # 切换暂停状态
   ```

3. **在 `update()` 方法开头添加：**
   ```python
   if self.paused:
       return  # 暂停时不更新游戏状态
   ```

4. **在 `draw()` 方法中添加暂停提示：**
   ```python
   if self.paused:
       # 绘制半透明背景
       overlay = pygame.Surface((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
       overlay.set_alpha(128)  # 半透明
       overlay.fill(config.BLACK)
       self.screen.blit(overlay, (0, 0))
       
       # 绘制暂停文字
       draw_text(self.screen, "游戏暂停", 64, 
                 config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 - 50)
       draw_text(self.screen, "按 P 继续", 36, 
                 config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 + 50)
   ```

**预期结果：**
- 按 P 键暂停游戏
- 再按 P 键继续游戏
- 暂停时显示提示

**测试：**
- 按 P 暂停，观察游戏是否停止
- 再按 P 继续，观察游戏是否继续

---

### 任务 8：添加开始菜单

**目标：** 游戏开始时显示菜单，按空格开始

**详细步骤：**

1. **在 `game/game.py` 的 `__init__` 方法中添加：**
   ```python
   self.menu = True  # 是否在菜单状态
   ```

2. **在 `handle_events()` 方法中添加：**
   ```python
   elif event.type == pygame.KEYDOWN:
       if self.menu and event.key == pygame.K_SPACE:
           self.menu = False  # 开始游戏
   ```

3. **在 `update()` 方法开头添加：**
   ```python
   if self.menu:
       return  # 菜单状态时不更新游戏
   ```

4. **在 `draw()` 方法中添加菜单绘制：**
   ```python
   if self.menu:
       # 绘制菜单背景
       self.screen.fill(config.BLACK)
       
       # 绘制标题
       draw_text(self.screen, "打飞机游戏", 72, 
                 config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 - 100)
       
       # 绘制提示
       draw_text(self.screen, "按空格键开始", 36, 
                 config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2)
       draw_text(self.screen, "方向键或 WASD 移动，空格键射击", 24, 
                 config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 + 50)
   ```

**预期结果：**
- 游戏开始时显示菜单
- 按空格键开始游戏

**测试：**
- 运行游戏，应该先看到菜单
- 按空格键，游戏开始

---

### 任务 9：添加难度递增

**目标：** 随着分数增加，游戏难度逐渐提高

**详细步骤：**

1. **在 `game/game.py` 的 `update()` 方法中，修改敌机生成逻辑：**
   ```python
   # 根据分数调整敌机生成速度
   base_spawn_rate = config.ENEMY_SPAWN_RATE
   # 分数越高，生成越快（最小值为 20）
   current_spawn_rate = max(20, base_spawn_rate - self.score // 50)
   
   self.enemy_spawn_counter += 1
   if self.enemy_spawn_counter >= current_spawn_rate:
       self.enemies.append(Enemy.spawn_random())
       self.enemy_spawn_counter = 0
   ```

2. **也可以调整敌机速度：**
   ```python
   # 在 Enemy 类中，根据分数调整速度
   # 或者在生成敌机时调整
   ```

**预期结果：**
- 分数越高，敌机出现越频繁
- 游戏难度逐渐提高

**测试：**
- 玩一段时间，观察敌机是否出现更频繁

---

## 📋 高级任务（挑战）

### 任务 10：添加道具系统

**目标：** 添加道具（加速、多子弹、护盾等）

**提示：**
1. 创建 `PowerUp` 类（类似 `Enemy` 类）
2. 随机生成道具
3. 玩家拾取后获得效果
4. 效果有时效性

**预期结果：**
- 道具从上方掉落
- 玩家拾取后获得效果
- 效果持续一段时间

---

### 任务 11：添加不同类型的敌机

**目标：** 创建快速敌机、慢速敌机、Boss 等

**提示：**
1. 创建 `FastEnemy` 类（继承 `Enemy`）
2. 创建 `Boss` 类（更大的敌机，需要多次击中）

**预期结果：**
- 多种类型的敌机
- 每种敌机有不同的特性

---

### 任务 12：添加音效

**目标：** 添加射击、爆炸等音效

**提示：**
1. 准备音效文件（.wav 格式）
2. 使用 `pygame.mixer.Sound()` 加载
3. 在适当的时候播放

**预期结果：**
- 射击时有音效
- 爆炸时有音效

---

### 任务 13：添加图片

**目标：** 用图片替换矩形

**提示：**
1. 准备图片文件（.png 格式，支持透明）
2. 使用 `pygame.image.load()` 加载
3. 使用 `screen.blit()` 绘制

**预期结果：**
- 玩家、敌机、子弹都有图片
- 游戏更美观

---

### 任务 14：添加排行榜

**目标：** 保存最高分

**提示：**
1. 使用文件保存分数
2. 读取历史最高分
3. 显示在游戏界面

**预期结果：**
- 游戏结束后保存分数
- 显示历史最高分

---

## ✅ 任务完成检查

完成每个任务后，检查：

- [ ] 代码能正常运行
- [ ] 功能按预期工作
- [ ] 没有明显的 bug
- [ ] 代码有适当的注释

---

## 🎓 学习建议

1. **从简单开始**：先完成初级任务，再挑战高级任务
2. **理解原理**：不要只是复制代码，要理解为什么这样做
3. **多尝试**：尝试不同的实现方式
4. **记录问题**：遇到问题时记录下来，学会解决
5. **分享交流**：和其他人分享你的作品

---

**加油！完成这些任务后，你就掌握了游戏开发的基础！** 🎮



