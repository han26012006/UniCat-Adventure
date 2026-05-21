# Import các thư viện cần thiết
import pygame  
import os  
import random  
import math 
from moviepy import VideoFileClip 
from moviepy import vfx  
import numpy as np  

# Khởi tạo Pygame và thiết lập màn hình
pygame.init()
WIDTH, HEIGHT = 800, 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Unicat Adventure")

# Khởi tạo âm thanh
pygame.mixer.init()
EXPLOSION_SOUND = pygame.mixer.Sound(os.path.join("graphic", "sfx_point.wav")) 
GAME_OVER_SOUND = pygame.mixer.Sound(os.path.join("graphic", "meow.gameover.mp3"))
HIT_SOUND = pygame.mixer.Sound(os.path.join("graphic", "meowhurt.mp3"))
pygame.mixer.music.load(os.path.join("graphic", "BGmusic2.mp3")) 
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(5)

# Tải và định dạng hình ảnh từ thư mục "graphic"
ASSET_FOLDER = "graphic" 
CAT = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "mèo kì lân.png")), (120, 110)) 
THIEN_THACH_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "thienthach.png")), (100, 100))  
UFO_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "UFO.png")), (50, 70)) 
ALIEN_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "alien.png")), (60, 60)) 
BACKGROUND_STAGE_1 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "bg1.png.jpg")), (WIDTH, HEIGHT))  
BACKGROUND_STAGE_2 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "background1 copy.png")), (WIDTH, HEIGHT))  
BACKGROUND_STAGE_3 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "trời mây.png")), (WIDTH, HEIGHT)) 
HEART_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "mạng sống.png")), (50, 30)) 
BULLET_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "rbow.png")), (90, 70))  
MINI_MONSTER_1 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "quái khiên.png")), (60, 60))  
MINI_MONSTER_2 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "quái đạn.png")), (60, 60))
MINI_MONSTER_3 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "quái tim.png")), (60, 60))  
SHIELD_ITEM = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "khiên.png")), (65, 60)) 
RAPID_FIRE_ITEM = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "đạn.png")), (65, 60))  
HEART_ITEM = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "tim.png")), (65, 50)) 
SHIELD_BUBBLE = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "bong bóng.png")), (175, 120))  
BOSS_PHASE_1 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "boss gđ1.png")), (200, 200)) 
BOSS_PHASE_2 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "boss gđ2.png")), (200, 200))  
BOSS_BULLET_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "đạn laser.png")), (60, 30))  
SPECIAL_BOSS_BULLET = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "đạn laser.png")), (60, 30)) 
MENU_BACKGROUND = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "màn hình chính.png")), (WIDTH, HEIGHT))  
ENDING_WINNER_BACKGROUND = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "endbg.png")), (WIDTH, HEIGHT)) 

# Cài đặt các hằng số cơ bản
FPS = 60  
CAT_SPEED = 5  
BULLET_SPEED = 7  
ASTEROID_SPEED = 4 
UFO_SPEED = 3  
MONSTER_SPEED = 1.5 
ALIEN_SPEED = 2 
BOSS_SPEED = 1.5 
MINI_MONSTER_X_SPEED = 1.5  
ITEM_SPEED = 4  
SHOOT_COOLDOWN = 500  
BOSS_SHOOT_COOLDOWN = 3000  
WHITE = (255, 255, 255) 
RED = (255, 0, 0) 
PINK = (234, 103, 135) 
DARK_BLUE = (25, 6, 66) 
GREEN = (0, 255, 0) 
BLACK = (0,0,0) 
YELLOW = (255, 242, 0) 
STAGE_1_SCORE = 50  
STAGE_2_SCORE = 400 

# Khởi tạo font chữ
pygame.font.init()
TITLE_FONT = pygame.font.Font(os.path.join("graphic", "PressStart2P-Regular.ttf"), 53) 
BUTTON_FONT = pygame.font.Font(os.path.join("graphic", "PressStart2P-Regular.ttf"), 30)  
MAIN_FONT = pygame.font.Font(os.path.join("graphic", "PressStart2P-Regular.ttf"), 20) 
GAME_OVER_FONT = pygame.font.Font(os.path.join("graphic", "PressStart2P-Regular.ttf"), 50) 

# Khởi tạo intro video
def play_intro_video():
    try:
        video_path = os.path.join("graphic", "introclipfixed.mp4")  
        if not os.path.exists(video_path):
            print(f"Không tìm thấy file video tại: {video_path}")
            return True
        video = VideoFileClip(video_path)  
        video = video.rotated(180)  
        video = video.resized(width=WIDTH + 350, height=HEIGHT + 400)
        clock = pygame.time.Clock()

        # Thêm văn bản hướng dẫn skip
        font = pygame.font.Font(None, 36)  
        skip_text = font.render("Press SPACE to skip", True, (255, 255, 255))  
        
        for frame in video.iter_frames(fps=30, dtype="uint8"):  
            for event in pygame.event.get():  
                if event.type == pygame.QUIT: 
                    video.close()
                    return False
                if event.type == pygame.KEYDOWN: 
                    if event.key == pygame.K_SPACE:  # Nhấn SPACE để skip
                        video.close()
                        return True
                    
            frame = frame.swapaxes(0, 1) 
            frame_surface = pygame.image.frombuffer(frame.tobytes(), (frame.shape[1], frame.shape[0]), "RGB")
            WIN.blit(frame_surface, (0, 0))  
            pygame.display.update()  
            clock.tick(30)  
        video.close()  # Đóng video sau khi phát xong
        return True
    except Exception as e:
        print(f"Lỗi khi phát video: {e}")
        return True  # Nếu có lỗi, bỏ qua video và tiếp tục game

# Khởi tạo outtro video
def play_ending_video():
    try:
        video_path = os.path.join("graphic", "videoending_fixed.mp4") 
        if not os.path.exists(video_path):
            print(f"Không tìm thấy file video tại: {video_path}")
            return True
        video = VideoFileClip(video_path)  
        video = video.rotated(180)  
        video = video.resized(width=WIDTH + 350, height=HEIGHT + 350)
        clock = pygame.time.Clock()
        for frame in video.iter_frames(fps=30, dtype="uint8"):  
            for event in pygame.event.get():  
                if event.type == pygame.QUIT: 
                    video.close()
                    return False
            frame = frame.swapaxes(0, 1)  
            frame_surface = pygame.image.frombuffer(frame.tobytes(), (frame.shape[1], frame.shape[0]), "RGB")
            WIN.blit(frame_surface, (0, 0))  
            pygame.display.update()  
            clock.tick(30)  
        video.close()  # Đóng video sau khi phát xong
        return True
    except Exception as e:
        print(f"Lỗi khi phát video kết thúc: {e}")
        return True  # Nếu có lỗi, chuyển sang màn hình chiến thắng

# Lớp Cat: đại diện cho nhân vật chính (mèo)
class Cat:
    def __init__(self, x, y):
        self.x = x  # Tọa độ x của mèo
        self.y = y  # Tọa độ y của mèo
        self.image = CAT  
        self.bullets = [] 
        self.last_shot_time = 0  
        self.shield = False  
        self.rapid_fire = False 
        self.rapid_fire_end_time = 0 
        self.special_bullet_hits = 0  

    def draw(self, window):
        if self.shield:  # Nếu có khiên, vẽ bong bóng khiên bao quanh mèo
            window.blit(SHIELD_BUBBLE, (self.x - 20, self.y - 10))
        window.blit(self.image, (self.x, self.y)) 
        for bullet in self.bullets:  
            bullet.draw(window)

    def move_bullets(self, asteroids, ufos, mini_monsters, boss, score, items, stage):
        new_aliens = []  # Danh sách alien mới sinh ra khi UFO bị phá
        for bullet in self.bullets[:]:  
            bullet.x += BULLET_SPEED 
            if bullet.x > WIDTH: 
                self.bullets.remove(bullet)
            else:
                hit = False  # Biến kiểm tra xem đạn có va chạm hay không
                for asteroid in asteroids[:]:   # Kiểm tra va chạm với thiên thạch
                    if bullet.collide(asteroid):
                        asteroids.remove(asteroid)  
                        score += 5  
                        if pygame.mixer.get_init():
                            EXPLOSION_SOUND.play()
                        hit = True
                        break
                for ufo in ufos[:]:  # Kiểm tra va chạm với UFO
                    if bullet.collide(ufo):
                        if stage == 2:  
                            new_aliens.append(Alien(ufo.x, ufo.y - 80, x_vel=-UFO_SPEED, y_vel=-ALIEN_SPEED))
                            new_aliens.append(Alien(ufo.x, ufo.y + 80, x_vel=-UFO_SPEED, y_vel=ALIEN_SPEED))
                        ufos.remove(ufo)  
                        score += 10  
                        if pygame.mixer.get_init():
                            EXPLOSION_SOUND.play()
                        hit = True
                        break
                for monster in mini_monsters[:]:  # Kiểm tra va chạm với quái vật nhỏ
                    if bullet.collide(monster):
                        if stage == 3 and isinstance(monster, MiniMonster):  
                            item_type = "shield" if monster.type == 1 else "rapid_fire" if monster.type == 2 else "heart"
                            items.append(Item(monster.x, monster.y, item_type))
                        mini_monsters.remove(monster)  
                        score += 20  
                        if pygame.mixer.get_init():
                            EXPLOSION_SOUND.play()
                        hit = True
                        break
                if boss and bullet.collide(boss):  # Kiểm tra va chạm với boss
                    boss.health -= 1 
                    score += 10  
                    if pygame.mixer.get_init():
                            EXPLOSION_SOUND.play()
                    hit = True
                if hit:  # Nếu đạn va chạm, xóa đạn
                    self.bullets.remove(bullet)
        mini_monsters.extend(new_aliens) 
        return score 

    def shoot(self):
        current_time = pygame.time.get_ticks()  
        cooldown = 200 if self.rapid_fire else SHOOT_COOLDOWN  
        if current_time - self.last_shot_time >= cooldown: 
            bullet = Bullet(self.x + self.image.get_width() - 50, self.y + self.image.get_height() // 2 - 52)  
            self.bullets.append(bullet)  
            self.last_shot_time = current_time 
        if self.rapid_fire and current_time >= self.rapid_fire_end_time:  
            self.rapid_fire = False  

    def collide(self, obj):
        return (
            self.x + self.image.get_width() > obj.x and
            self.x < obj.x + obj.image.get_width() and
            self.y < obj.y + obj.image.get_height() and
            self.y + self.image.get_height() > obj.y
        )

    def activate_item(self, item_type):
        if item_type == "shield":  
            self.shield = True  # Kích hoạt khiên
        elif item_type == "rapid_fire":  
            self.rapid_fire = True  # Kích hoạt bắn nhanh
            self.rapid_fire_end_time = pygame.time.get_ticks() + 2000 
        elif item_type == "heart": 
            return 1  # Tăng 1 mạng
        return 0 

# Lớp Bullet: đại diện cho đạn của mèo
class Bullet:
    def __init__(self, x, y):
        self.x = x  
        self.y = y  
        self.image = BULLET_IMG  

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

    def collide(self, obj):
        return (
            self.x < obj.x + obj.image.get_width() and
            self.x + self.image.get_width() > obj.x and
            self.y < obj.y + obj.image.get_height() and
            self.y + self.image.get_height() > obj.y
        )

# Lớp Asteroid: đại diện cho thiên thạch
class Asteroid:
    def __init__(self):
        self.x = random.randint(WIDTH - WIDTH // 3, WIDTH) 
        self.y = random.randint(0, HEIGHT // 4)  
        self.image = THIEN_THACH_IMG  

    def move(self):
        self.x -= ASTEROID_SPEED  
        self.y += ASTEROID_SPEED // 2 

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

# Lớp Ufo: đại diện cho UFO
class Ufo:
    def __init__(self):
        self.x = WIDTH  
        self.y = random.randint(0, HEIGHT - UFO_IMG.get_height()) 
        self.image = UFO_IMG  

    def move(self):
        self.x -= UFO_SPEED  

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

# Lớp Alien: đại diện cho alien ở Stage 2
class Alien:
    def __init__(self, x, y, x_vel, y_vel):
        self.x = x 
        self.y = y  
        self.image = ALIEN_IMG  
        self.x_vel = x_vel 
        self.y_vel = y_vel 

    def move(self):
        self.x += self.x_vel 
        self.y += self.y_vel  
        if self.y <= 0:  
            self.y = 0
            self.y_vel = ALIEN_SPEED
        elif self.y + self.image.get_height() >= HEIGHT:  
            self.y = HEIGHT - self.image.get_height()
            self.y_vel = -ALIEN_SPEED

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

# Lớp MiniMonster: quái vật nhỏ (dùng ở Stage 3)
class MiniMonster:
    def __init__(self, x, y, type):
        self.x = x 
        self.y = y  
        self.type = type  
        self.image = MINI_MONSTER_1 if type == 1 else MINI_MONSTER_2 if type == 2 else MINI_MONSTER_3  
        self.x_vel = -MINI_MONSTER_X_SPEED  
        self.y_vel = random.choice([-MONSTER_SPEED, MONSTER_SPEED])  

    def move(self):
        self.x += self.x_vel 
        self.y += self.y_vel  
        if self.y <= 0:  
            self.y = 0
            self.y_vel = MONSTER_SPEED
        elif self.y + self.image.get_height() >= HEIGHT:  
            self.y = HEIGHT - self.image.get_height()
            self.y_vel = -MONSTER_SPEED

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

# Lớp Item: vật phẩm rơi ra từ quái vật nhỏ (chỉ dùng ở Stage 3)
class Item:
    def __init__(self, x, y, type):
        self.x = x 
        self.y = y 
        self.type = type  
        self.image = SHIELD_ITEM if type == "shield" else RAPID_FIRE_ITEM if type == "rapid_fire" else HEART_ITEM  
        self.speed = -ITEM_SPEED 

    def move(self):
        self.x += self.speed 

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

    def collide(self, obj):
        return (
            self.x < obj.x + obj.image.get_width() and
            self.x + self.image.get_width() > obj.x and
            self.y < obj.y + obj.image.get_height() and
            self.y + self.image.get_height() > obj.y
        )

# Lớp BossBullet: đạn của boss
class BossBullet:
    def __init__(self, x, y, angle, speed, special=False):
        self.x = x  
        self.y = y  
        self.image = SPECIAL_BOSS_BULLET if special else BOSS_BULLET_IMG  
        self.angle = angle  
        self.speed = speed  
        self.special = special  

    def move(self):
        self.x += self.speed * math.cos(self.angle)  
        self.y += self.speed * math.sin(self.angle)  

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

    def collide(self, obj):
        return (
            self.x < obj.x + obj.image.get_width() and
            self.x + self.image.get_width() > obj.x and
            self.y < obj.y + obj.image.get_height() and
            self.y + self.image.get_height() > obj.y
        )

# Lớp Boss: quái vật lớn ở Stage 3
class Boss:
    def __init__(self):
        self.x = random.randint(WIDTH // 2, WIDTH - BOSS_PHASE_1.get_width())  
        self.y = random.randint(0, HEIGHT - BOSS_PHASE_1.get_width())  
        self.health = 100  
        self.max_health = 100  
        self.bullets = [] 
        self.last_shot_time = 0  
        self.is_dead = False 
        self.fall_speed = 5
        self.x_vel = random.choice([-BOSS_SPEED, BOSS_SPEED])  
        self.y_vel = random.choice([-BOSS_SPEED, BOSS_SPEED])  
        self.move_timer = 0  
        self.time = 0  
        self.phase = 1  
        self.image = BOSS_PHASE_1  
        self.shooting_phase = True  
        self.shooting_timer = 0  
        self.bullet_count = 0  
        self.last_bullet_time = 0 

    def move(self):
        if not self.is_dead:  
            self.time += 0.05
            sin_offset = math.sin(self.time) * 50
            self.y += sin_offset * 0.1
            self.x += self.x_vel
            if self.x < WIDTH // 2: 
                self.x = WIDTH // 2
                self.x_vel = -self.x_vel
            elif self.x > WIDTH - self.image.get_width():  
                self.x = WIDTH - self.image.get_width()
                self.x_vel = -self.x_vel
            if self.y < 0:  
                self.y = 0
                self.y_vel = -self.y_vel
            elif self.y > HEIGHT - self.image.get_height():  
                self.y = HEIGHT - self.image.get_height()
                self.y_vel = -self.y_vel
            self.move_timer += 1
            if self.move_timer >= 30:
                self.x_vel = random.choice([-BOSS_SPEED, BOSS_SPEED])
                self.y_vel = random.choice([-BOSS_SPEED, BOSS_SPEED])
                self.move_timer = 0
            if self.health <= self.max_health // 2 and self.phase == 1:
                self.phase = 2
                self.image = BOSS_PHASE_2
        else:  # Nếu boss đã chết
            self.y += self.fall_speed  
            # Không cần giữ lại ở mép dưới nữa, để boss rơi ra khỏi màn hình hoàn toàn

    def shoot(self):
        current_time = pygame.time.get_ticks()  
        speed = 5 if self.phase == 1 else 6  # Tốc độ đạn (giai đoạn 1: 5, giai đoạn 2: 6)
        if not self.is_dead: 
            center_x = self.x + self.image.get_width() // 2 
            center_y = self.y + self.image.get_height() // 2 + 20  
            if self.phase == 1:  # Giai đoạn 1: bắn 3 viên đạn theo 3 góc khác nhau
                if current_time - self.last_shot_time >= BOSS_SHOOT_COOLDOWN:
                    base_angle = math.pi
                    self.bullets.append(BossBullet(center_x - 100, center_y, base_angle - 0.6, speed))
                    self.bullets.append(BossBullet(center_x - 100, center_y, base_angle, speed))
                    self.bullets.append(BossBullet(center_x - 100, center_y, base_angle + 0.6, speed))
                    self.last_shot_time = current_time
            else:  # Giai đoạn 2: bắn 3 tia đạn cố định, không di chuyển theo boss
                if self.shooting_phase:  
                    if self.bullet_count < 5: 
                        if current_time - self.last_bullet_time >= 100:  
                            if self.bullet_count == 0: 
                                self.fixed_x = center_x - 100  
                                self.fixed_y = center_y       
                            base_angle = math.pi
                            # Sử dụng vị trí cố định thay vì vị trí hiện tại của boss
                            self.bullets.append(BossBullet(self.fixed_x, self.fixed_y, base_angle - 0.7, speed))
                            self.bullets.append(BossBullet(self.fixed_x, self.fixed_y, base_angle, speed))
                            self.bullets.append(BossBullet(self.fixed_x, self.fixed_y, base_angle + 0.7, speed))
                            self.bullet_count += 1
                            self.last_bullet_time = current_time
                    else:  # Đã bắn đủ 5 lần, chuyển sang trạng thái nghỉ
                        self.shooting_phase = False
                        self.shooting_timer = 0
                        self.bullet_count = 0  
                else:  # Đang ở trạng thái nghỉ
                    self.shooting_timer += 1
                    if self.shooting_timer >= 120:  
                        self.shooting_phase = True  
                        self.shooting_timer = 0

    def draw(self, window):
        # Chỉ vẽ boss và thanh máu nếu boss chưa rơi ra khỏi màn hình hoàn toàn
        if self.y < HEIGHT + 10:  
            window.blit(self.image, (self.x, self.y)) 
            for bullet in self.bullets: 
                bullet.draw(window)
            # Vẽ thanh máu (di chuyển cùng boss)
            health_bar_width = self.image.get_width()  
            health_ratio = self.health / self.max_health  
            pygame.draw.rect(window, RED, (self.x, self.y - 10, health_bar_width, 10)) 
            pygame.draw.rect(window, GREEN, (self.x, self.y - 10, health_bar_width * health_ratio, 10))  

# Hàm reset_game: đặt lại trạng thái trò chơi
def reset_game():
    return {
        "lives": 5, 
        "score": 0,  
        "cat": Cat(50, HEIGHT // 2),  
        "asteroids": [],  
        "ufos": [],  
        "mini_monsters": [],  
        "items": [],  
        "boss": None, 
        "spawn_timer": pygame.time.get_ticks(), 
        "game_over": False,  
        "stage": 1,  
    }

# Hàm main_menu: hiển thị màn hình chính (Main Menu)
def main_menu():
    clock = pygame.time.Clock()  
    run = True  
    start_button_1 = pygame.Rect(WIDTH // 2 - 170, HEIGHT // 2 + 85, 200, 50)  
    start_button_2 = pygame.Rect(WIDTH // 2 - 175, HEIGHT // 2 + 80, 210, 60 ) 

    while run:
        clock.tick(FPS)  
        for event in pygame.event.get():  
            if event.type == pygame.QUIT:  
                return False
            if event.type == pygame.MOUSEBUTTONDOWN:  # Nếu nhấn chuột
                if start_button_1.collidepoint(event.pos):  # Nếu nhấn vào nút "START"
                    return True
            if event.type == pygame.KEYDOWN:  # Nếu nhấn phím
                if event.key == pygame.K_RETURN:  # Nếu nhấn Enter
                    return True

        WIN.blit(MENU_BACKGROUND, (0, 0))  
        title_label_1 = TITLE_FONT.render("UNICAT", 1, DARK_BLUE)  
        title_label_2 = TITLE_FONT.render("ADVENTURE", 1, DARK_BLUE)  
        WIN.blit(title_label_1, (WIDTH // 2 - title_label_1.get_width() // 2 - 225, HEIGHT // 2 - 100))  
        WIN.blit(title_label_2, (WIDTH // 2 - title_label_2.get_width() // 2 - 148, HEIGHT // 2 - 20))  
        pygame.draw.rect(WIN, BLACK, start_button_2) 
        pygame.draw.rect(WIN, PINK, start_button_1) 
        start_label = BUTTON_FONT.render("START", 1, WHITE) 
        WIN.blit(start_label, (start_button_1.x + (start_button_1.width - start_label.get_width()) // 2 ,
                                start_button_1.y + (start_button_1.height - start_label.get_height()) // 2 ))  
        pygame.display.update()  

    return False

# Hàm main: chạy trò chơi chính
def main():
    clock = pygame.time.Clock()  
    run = True  
    while run:  
        if not main_menu():  
            run = False
            break

        if not play_intro_video():  
            run = False
            break

        game_state = reset_game()  # Khởi tạo trạng thái game
        lives = game_state["lives"] 
        score = game_state["score"]  
        cat = game_state["cat"]  
        asteroids = game_state["asteroids"]  
        ufos = game_state["ufos"]  
        mini_monsters = game_state["mini_monsters"]  
        items = game_state["items"]  
        boss = game_state["boss"]
        spawn_timer = game_state["spawn_timer"] 
        game_over = game_state["game_over"] 
        stage = game_state["stage"]  
        boss_spawned = False 
        show_winner_screen = False  
        game_over_sound_played = False 

        # Hàm redraw_window: vẽ lại toàn bộ màn hình game
        def redraw_window():
            if show_winner_screen:  # Nếu hiển thị màn hình chiến thắng
                WIN.blit(ENDING_WINNER_BACKGROUND, (0, 0)) 
                result_label = GAME_OVER_FONT.render("WINNER!", 1, YELLOW) 
                final_score_label = MAIN_FONT.render(f"FINAL SCORE: {score}", 1, WHITE)  
                back_label = MAIN_FONT.render("Press B to return to Menu", 1, WHITE)  
                restart_label = MAIN_FONT.render("Press R to restart", 1, WHITE) 
                WIN.blit(result_label, (WIDTH // 2 - result_label.get_width() // 2 - 130, HEIGHT // 2 - 50))  
                WIN.blit(final_score_label, (WIDTH // 2 - final_score_label.get_width() // 2 - 140, HEIGHT // 2 + 20))  
                WIN.blit(back_label, (WIDTH // 2 - back_label.get_width() // 2 - 140, HEIGHT // 2 + 60))  
                WIN.blit(restart_label, (WIDTH // 2 - restart_label.get_width() // 2 - 140, HEIGHT // 2 + 100))  
            else:  # Nếu đang chơi hoặc game over
                if stage == 1:  # Nếu ở Stage 1, vẽ nền Stage 1
                    WIN.blit(BACKGROUND_STAGE_1, (0, 0))
                elif stage == 2:  # Nếu ở Stage 2, vẽ nền Stage 2
                    WIN.blit(BACKGROUND_STAGE_2, (0, 0))
                else:  # Nếu ở Stage 3, vẽ nền Stage 3
                    WIN.blit(BACKGROUND_STAGE_3, (0, 0))
                for i in range(lives):  # Vẽ số mạng (trái tim) ở góc trên bên trái
                    WIN.blit(HEART_IMG, (3 + i * 35, 20))
                score_label = MAIN_FONT.render(f"Score: {score}", 1, WHITE)  
                stage_label = MAIN_FONT.render(f"Stage: {stage}", 1, WHITE)  
                WIN.blit(score_label, (10, 60)) 
                WIN.blit(stage_label, (WIDTH - stage_label.get_width() - 10, 20))  
                cat.draw(WIN) 
                for asteroid in asteroids:  
                    asteroid.draw(WIN)
                for ufo in ufos:  
                    ufo.draw(WIN)
                for monster in mini_monsters: 
                    monster.draw(WIN)
                for item in items: 
                    item.draw(WIN)
                if boss:  
                    boss.draw(WIN)
                if game_over:  # Nếu game over (bất kể stage nào)
                    result_label = GAME_OVER_FONT.render("GAME OVER!", 1, RED)  
                    final_score_label = MAIN_FONT.render(f"FINAL SCORE: {score}", 1, WHITE)  
                    back_label = MAIN_FONT.render("Press B to return to Menu", 1, WHITE) 
                    restart_label = MAIN_FONT.render("Press R to restart", 1, WHITE)
                    WIN.blit(result_label, (WIDTH // 2 - result_label.get_width() // 2, HEIGHT // 2 - 50)) 
                    WIN.blit(final_score_label, (WIDTH // 2 - final_score_label.get_width() // 2, HEIGHT // 2 + 20))  
                    WIN.blit(back_label, (WIDTH // 2 - back_label.get_width() // 2, HEIGHT // 2 + 60)) 
                    WIN.blit(restart_label, (WIDTH // 2 - restart_label.get_width() // 2, HEIGHT // 2 + 100))  
            pygame.display.update() 

        # Vòng lặp game chính
        game_running = True
        while game_running:
            clock.tick(FPS) 
            redraw_window()  

            if not game_over and not show_winner_screen:  
                for event in pygame.event.get():  
                    if event.type == pygame.QUIT:  
                        game_running = False
                        run = False

                # Điều khiển di chuyển của mèo
                keys = pygame.key.get_pressed()
                if keys[pygame.K_UP] and cat.y - CAT_SPEED > 0:  
                    cat.y -= CAT_SPEED
                if keys[pygame.K_DOWN] and cat.y + cat.image.get_height() + CAT_SPEED <= HEIGHT:  
                    cat.y += CAT_SPEED
                if keys[pygame.K_SPACE]:  # Bắn đạn khi nhấn phím Space
                    cat.shoot()

                # Quản lý giai đoạn game dựa trên điểm số
                if score < STAGE_1_SCORE:  # Stage 1: chỉ có thiên thạch
                    stage = 1
                    if pygame.time.get_ticks() - spawn_timer > 1000: 
                        asteroids.append(Asteroid())
                        spawn_timer = pygame.time.get_ticks()
                elif score < STAGE_2_SCORE:  # Stage 2: có thiên thạch và UFO
                    stage = 2
                    if pygame.time.get_ticks() - spawn_timer > 1500:  
                        asteroids.append(Asteroid())
                        ufos.append(Ufo())
                        spawn_timer = pygame.time.get_ticks()
                else:  # Stage 3: có boss và quái vật nhỏ
                    stage = 3
                    if not boss_spawned: 
                        boss = Boss()
                        boss_spawned = True
                    if pygame.time.get_ticks() - spawn_timer > 2000:  
                        monster_type = random.randint(1, 3)
                        mini_monsters.append(MiniMonster(WIDTH, random.randint(0, HEIGHT - 50), monster_type))
                        spawn_timer = pygame.time.get_ticks()

                # Di chuyển đạn của mèo và cập nhật điểm số
                score = cat.move_bullets(asteroids, ufos, mini_monsters, boss, score, items, stage)

                # Di chuyển và kiểm tra va chạm với thiên thạch
                for asteroid in asteroids[:]:
                    asteroid.move()
                    if cat.collide(asteroid):  # Nếu mèo va chạm với thiên thạch
                        lives -= 1 if not cat.shield else 0 
                        if pygame.mixer.get_init():
                            HIT_SOUND.play()
                        cat.shield = False if cat.shield else cat.shield  
                        asteroids.remove(asteroid) 
                    elif asteroid.x < -asteroid.image.get_width():  
                        asteroids.remove(asteroid)

                # Di chuyển và kiểm tra va chạm với UFO
                for ufo in ufos[:]:
                    ufo.move()
                    if cat.collide(ufo):  # Nếu mèo va chạm với UFO
                        lives -= 1 if not cat.shield else 0  
                        if pygame.mixer.get_init():
                            HIT_SOUND.play()
                        cat.shield = False if cat.shield else cat.shield 
                        ufos.remove(ufo) 
                    elif ufo.x < -ufo.image.get_width():  
                        ufos.remove(ufo)

                # Di chuyển và kiểm tra va chạm với quái vật nhỏ
                for monster in mini_monsters[:]:
                    monster.move()
                    if cat.collide(monster):  # Nếu mèo va chạm với quái vật nhỏ
                        lives -= 1 if not cat.shield else 0  
                        if pygame.mixer.get_init():
                            HIT_SOUND.play()
                        cat.shield = False if cat.shield else cat.shield 
                        mini_monsters.remove(monster)  
                    elif monster.x < -monster.image.get_width():  
                        mini_monsters.remove(monster)

                # Di chuyển và kiểm tra va chạm với vật phẩm
                for item in items[:]:
                    item.move()
                    if cat.collide(item):  
                        lives += cat.activate_item(item.type) 
                        items.remove(item)  
                    elif item.x < -item.image.get_width():  
                        items.remove(item)

                # Quản lý boss
                if boss:
                    boss.move()
                    boss.shoot()  
                    for bullet in boss.bullets[:]:  # Di chuyển và kiểm tra va chạm với đạn của boss
                        bullet.move()
                        if cat.collide(bullet): 
                            if not cat.shield: 
                                if stage == 3 and boss.phase == 2 and bullet.special:  
                                    cat.special_bullet_hits += 1 
                                    if cat.special_bullet_hits >= 5: 
                                        lives -= 2  
                                        if pygame.mixer.get_init():
                                            HIT_SOUND.play()
                                        cat.special_bullet_hits = 0  
                                else:  # Nếu không phải Stage 3 giai đoạn 2 hoặc không phải đạn đặc biệt
                                    lives -= 1  
                                    if pygame.mixer.get_init():
                                        HIT_SOUND.play()
                            cat.shield = False if cat.shield else cat.shield 
                            boss.bullets.remove(bullet) 
                        elif bullet.x < 0 or bullet.y < 0 or bullet.y > HEIGHT: 
                            boss.bullets.remove(bullet)
                    if boss.health <= 0 and not boss.is_dead:  
                        boss.is_dead = True 
                    if boss.is_dead and boss.y >= HEIGHT + boss.image.get_height():  
                        if play_ending_video():  # Phát video kết thúc
                            show_winner_screen = True  # Hiển thị màn hình chiến thắng sau video
                        else:
                            game_running = False  # Nếu thoát video thì thoát game
                            run = False

                if lives <= 0 and not game_over_sound_played:  
                    if pygame.mixer.get_init():
                        pygame.mixer.music.stop() 
                        GAME_OVER_SOUND.play()  
                        game_over_sound_played = True  
                    game_over = True  

            else:  # Nếu game over hoặc hiển thị màn hình chiến thắng
                for event in pygame.event.get():  
                    if event.type == pygame.QUIT:  
                        game_running = False
                        run = False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_r:  # Nếu nhấn phím R (khởi động lại game)
                            pygame.mixer.stop() 
                            pygame.mixer.music.play(-1) 
                            game_state = reset_game()  
                            lives = game_state["lives"]
                            score = game_state["score"]
                            cat = game_state["cat"]
                            asteroids = game_state["asteroids"]
                            ufos = game_state["ufos"]
                            mini_monsters = game_state["mini_monsters"]
                            items = game_state["items"]
                            boss = game_state["boss"]
                            spawn_timer = game_state["spawn_timer"]
                            game_over = game_state["game_over"]
                            stage = game_state["stage"]
                            boss_spawned = False
                            show_winner_screen = False
                            game_over_sound_played = False  
                        elif event.key == pygame.K_b:  # Nếu nhấn phím B (quay lại menu)
                            pygame.mixer.stop() 
                            pygame.mixer.music.play(-1) 
                            game_running = False  

    pygame.quit() 

main()  