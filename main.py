import sys
import random

import pygame


# 游戏配置
CELL_SIZE = 20          # 每个格子的像素大小
GRID_WIDTH = 30         # 横向格子数
GRID_HEIGHT = 20        # 纵向格子数
SCREEN_WIDTH = CELL_SIZE * GRID_WIDTH
SCREEN_HEIGHT = CELL_SIZE * GRID_HEIGHT
FPS = 10                # 贪吃蛇移动速度（帧率）

COLOR_BG = (30, 30, 30)
COLOR_GRID = (40, 40, 40)
COLOR_SNAKE = (0, 200, 0)
COLOR_FOOD = (200, 50, 50)
COLOR_TEXT = (240, 240, 240)


def draw_grid(surface: pygame.Surface) -> None:
    """画背景网格，仅用于美观。"""
    for x in range(0, SCREEN_WIDTH, CELL_SIZE):
        pygame.draw.line(surface, COLOR_GRID, (x, 0), (x, SCREEN_HEIGHT))
    for y in range(0, SCREEN_HEIGHT, CELL_SIZE):
        pygame.draw.line(surface, COLOR_GRID, (0, y), (SCREEN_WIDTH, y))


def random_food_position(snake_body: list[tuple[int, int]]) -> tuple[int, int]:
    """随机生成一个不在蛇身上的食物位置（以格子为单位）。"""
    while True:
        pos = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
        if pos not in snake_body:
            return pos


def game_over(screen: pygame.Surface, clock: pygame.time.Clock, score: int) -> None:
    """显示游戏结束画面，然后退出程序。"""
    font_big = pygame.font.SysFont("consolas", 48)
    font_small = pygame.font.SysFont("consolas", 24)

    text_game_over = font_big.render("Game Over", True, COLOR_TEXT)
    text_score = font_small.render(f"Score: {score}", True, COLOR_TEXT)
    text_hint = font_small.render("Press any key to exit", True, COLOR_TEXT)

    screen.fill(COLOR_BG)
    draw_grid(screen)

    rect_game_over = text_game_over.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40))
    rect_score = text_score.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    rect_hint = text_hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))

    screen.blit(text_game_over, rect_game_over)
    screen.blit(text_score, rect_score)
    screen.blit(text_hint, rect_hint)

    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                waiting = False
        clock.tick(15)

    pygame.quit()
    sys.exit()


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("贪吃蛇 Snake (方向键控制)")
    clock = pygame.time.Clock()

    # 蛇身：用格子坐标表示，从蛇头到蛇尾
    snake: list[tuple[int, int]] = [
        (GRID_WIDTH // 2, GRID_HEIGHT // 2),
        (GRID_WIDTH // 2 - 1, GRID_HEIGHT // 2),
        (GRID_WIDTH // 2 - 2, GRID_HEIGHT // 2),
    ]
    direction = (1, 0)  # 初始向右移动 (dx, dy)

    food = random_food_position(snake)
    score = 0

    font_score = pygame.font.SysFont("consolas", 24)

    while True:
        # 处理事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, 1):
                    direction = (0, -1)
                elif event.key == pygame.K_DOWN and direction != (0, -1):
                    direction = (0, 1)
                elif event.key == pygame.K_LEFT and direction != (1, 0):
                    direction = (-1, 0)
                elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                    direction = (1, 0)

        # 计算新的蛇头位置
        head_x, head_y = snake[0]
        dx, dy = direction
        new_head = (head_x + dx, head_y + dy)

        # 撞墙检测
        if not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT):
            game_over(screen, clock, score)

        # 撞到自己
        if new_head in snake:
            game_over(screen, clock, score)

        # 移动蛇身：在头部插入新的位置
        snake.insert(0, new_head)

        # 吃到食物
        if new_head == food:
            score += 1
            food = random_food_position(snake)
        else:
            # 没吃到就去掉最后一节
            snake.pop()

        # 绘制
        screen.fill(COLOR_BG)
        draw_grid(screen)

        # 画食物
        food_rect = pygame.Rect(food[0] * CELL_SIZE, food[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, COLOR_FOOD, food_rect)

        # 画蛇
        for x, y in snake:
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, COLOR_SNAKE, rect)

        # 显示分数
        text_score = font_score.render(f"Score: {score}", True, COLOR_TEXT)
        screen.blit(text_score, (10, 5))

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()

