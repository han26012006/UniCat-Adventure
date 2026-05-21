# Import các thư viện cần thiết
import pygame  # Thư viện chính để xử lý đồ họa, sự kiện, và âm thanh trong game
import os  # Thư viện để thao tác với hệ thống file (dùng để tải hình ảnh từ thư mục)
import random  # Thư viện để tạo số ngẫu nhiên (dùng để sinh vị trí, hướng di chuyển, v.v.)
import math  # Thư viện toán học (dùng để tính toán góc, sóng sin cho chuyển động của boss)
from moviepy import VideoFileClip  # Import trực tiếp từ moviepy để phát video
from moviepy import vfx  # Import vfx để sử dụng các hiệu ứng
import numpy as np  # Để xử lý frame video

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
pygame.mixer.music.load(os.path.join("graphic", "BGmusic2.mp3"))  # Load file nhạc trước
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(5)

# Tải và định dạng hình ảnh từ thư mục "graphic"
ASSET_FOLDER = "graphic"  # Thư mục chứa hình ảnh, dùng để tham chiếu đường dẫn
CAT = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "mèo kì lân.png")), (120, 110))  # Hình ảnh con mèo (nhân vật chính)
THIEN_THACH_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "thienthach.png")), (100, 100))  # Hình ảnh thiên thạch
UFO_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "UFO.png")), (50, 70))  # Hình ảnh UFO
ALIEN_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "alien.png")), (60, 60))  # Hình ảnh alien
BACKGROUND_STAGE_1 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "bg1.png.jpg")), (WIDTH, HEIGHT))  # Nền Stage 1
BACKGROUND_STAGE_2 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "background1 copy.png")), (WIDTH, HEIGHT))  # Nền Stage 2
BACKGROUND_STAGE_3 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "trời mây.png")), (WIDTH, HEIGHT))  # Nền Stage 3
HEART_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "mạng sống.png")), (50, 30))  # Hình ảnh trái tim (mạng sống)
BULLET_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "rbow.png")), (90, 70))  # Hình ảnh đạn của mèo
MINI_MONSTER_1 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "quái khiên.png")), (60, 60))  # Hình ảnh quái vật nhỏ (loại 1: rơi khiên)
MINI_MONSTER_2 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "quái đạn.png")), (60, 60))  # Hình ảnh quái vật nhỏ (loại 2: rơi đạn nhanh)
MINI_MONSTER_3 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "quái tim.png")), (60, 60))  # Hình ảnh quái vật nhỏ (loại 3: rơi tim)
SHIELD_ITEM = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "khiên.png")), (65, 60))  # Hình ảnh vật phẩm khiên
RAPID_FIRE_ITEM = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "đạn.png")), (65, 60))  # Hình ảnh vật phẩm đạn nhanh
HEART_ITEM = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "tim.png")), (65, 50))  # Hình ảnh vật phẩm tim
SHIELD_BUBBLE = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "bong bóng.png")), (175, 120))  # Hình ảnh bong bóng khiên (bao quanh mèo)
BOSS_PHASE_1 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "boss gđ1.png")), (200, 200))  # Hình ảnh boss giai đoạn 1
BOSS_PHASE_2 = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "boss gđ2.png")), (200, 200))  # Hình ảnh boss giai đoạn 2
BOSS_BULLET_IMG = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "đạn laser.png")), (60, 30))  # Hình ảnh đạn thường của boss
SPECIAL_BOSS_BULLET = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "đạn laser.png")), (60, 30))  # Hình ảnh đạn đặc biệt của boss
MENU_BACKGROUND = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "màn hình chính.png")), (WIDTH, HEIGHT))  # Hình ảnh nền màn hình chính
ENDING_WINNER_BACKGROUND = pygame.transform.scale(pygame.image.load(os.path.join("graphic", "endbg.png")), (WIDTH, HEIGHT))  # Nền khi thắng 

# Cài đặt các hằng số cơ bản
FPS = 60  # Số khung hình trên giây (frame per second), điều khiển tốc độ game
CAT_SPEED = 5  # Tốc độ di chuyển của mèo
BULLET_SPEED = 7  # Tốc độ di chuyển của đạn mèo
ASTEROID_SPEED = 4  # Tốc độ di chuyển của thiên thạch
UFO_SPEED = 3  # Tốc độ di chuyển của UFO
MONSTER_SPEED = 1.5  # Tốc độ di chuyển dọc của quái vật nhỏ
ALIEN_SPEED = 2  # Tốc độ di chuyển dọc của alien
BOSS_SPEED = 1.5  # Tốc độ di chuyển của boss
MINI_MONSTER_X_SPEED = 1.5  # Tốc độ di chuyển ngang của quái vật nhỏ
ITEM_SPEED = 4  # Tốc độ di chuyển của vật phẩm
SHOOT_COOLDOWN = 500  # Thời gian chờ giữa các lần bắn của mèo (ms)
BOSS_SHOOT_COOLDOWN = 3000  # Thời gian chờ giữa các lần bắn của boss ở giai đoạn 1 (ms)
WHITE = (255, 255, 255)  # Màu sắc (RGB) dùng để vẽ văn bản, thanh máu, v.v.
RED = (255, 0, 0)  # Màu sắc (RGB) dùng để vẽ văn bản, thanh máu, v.v.
PINK = (234, 103, 135) # Màu sắc (RGB) dùng vẽ nút Start
DARK_BLUE = (25, 6, 66) # Màu sắc (RGB) để vẽ tự đề game
GREEN = (0, 255, 0)  # Màu sắc (RGB) dùng để vẽ văn bản, thanh máu, v.v.
BLACK = (0,0,0) # Màu sắc (RGB) vẽ rìa nút Start
YELLOW = (255, 242, 0) #Màu sắc (RGB) vẽ WINNER
STAGE_1_SCORE = 50  # Cần đạt 50 điểm để sang stage 2
STAGE_2_SCORE = 400  # Cần đạt 400 điểm để sang stage 3

# Khởi tạo font chữ
pygame.font.init()
TITLE_FONT = pygame.font.Font(os.path.join("graphic", "PressStart2P-Regular.ttf"), 53)  # Font cho tiêu đề
BUTTON_FONT = pygame.font.Font(os.path.join("graphic", "PressStart2P-Regular.ttf"), 30)  # Font cho nút
MAIN_FONT = pygame.font.Font(os.path.join("graphic", "PressStart2P-Regular.ttf"), 20)  # Font cho văn bản chính
GAME_OVER_FONT = pygame.font.Font(os.path.join("graphic", "PressStart2P-Regular.ttf"), 50)  # Font cho thông báo game over

# Khởi tạo intro video
def play_intro_video():
    try:
        video_path = os.path.join("graphic", "introclipfixed.mp4")  # Sử dụng đường dẫn tương đối
        if not os.path.exists(video_path):
            print(f"Không tìm thấy file video tại: {video_path}")
            return True
        video = VideoFileClip(video_path)  # Tải video
        video = video.rotated(180)  # Xoay 180 độ để sửa lỗi ngược 
        video = video.resized(width=WIDTH + 350, height=HEIGHT + 400)
        clock = pygame.time.Clock()

        # Thêm văn bản hướng dẫn skip
        font = pygame.font.Font(None, 36)  # Font cho văn bản skip
        skip_text = font.render("Press SPACE to skip", True, (255, 255, 255))  # Văn bản trắng
        
        for frame in video.iter_frames(fps=30, dtype="uint8"):  # Duyệt qua từng frame của video
            for event in pygame.event.get():  # Xử lý sự kiện trong lúc phát video
                if event.type == pygame.QUIT:  # Nếu nhấn nút thoát
                    video.close()
                    return False
                if event.type == pygame.KEYDOWN:  # Nếu nhấn phím
                    if event.key == pygame.K_SPACE:  # Nhấn SPACE để skip
                        video.close()
                        return True
                    
            frame = frame.swapaxes(0, 1)  # Đổi trục để phù hợp với Pygame
            frame_surface = pygame.image.frombuffer(frame.tobytes(), (frame.shape[1], frame.shape[0]), "RGB")
            WIN.blit(frame_surface, (0, 0))  # Vẽ frame lên màn hình
            pygame.display.update()  # Cập nhật màn hình
            clock.tick(30)  # Giữ FPS của video ở mức 30
        video.close()  # Đóng video sau khi phát xong
        return True
    except Exception as e:
        print(f"Lỗi khi phát video: {e}")
        return True  # Nếu có lỗi, bỏ qua video và tiếp tục game

# Khởi tạo outtro video
def play_ending_video():
    try:
        video_path = os.path.join("graphic", "videoending_fixed.mp4")  # Đường dẫn video kết thúc 
        if not os.path.exists(video_path):
            print(f"Không tìm thấy file video tại: {video_path}")
            return True
        video = VideoFileClip(video_path)  # Tải video
        video = video.rotated(180)  # Xoay 180 độ để sửa lỗi ngược 
        video = video.resized(width=WIDTH + 350, height=HEIGHT + 350)
        clock = pygame.time.Clock()
        for frame in video.iter_frames(fps=30, dtype="uint8"):  # Duyệt qua từng frame của video
            for event in pygame.event.get():  # Xử lý sự kiện trong lúc phát video
                if event.type == pygame.QUIT:  # Nếu nhấn nút thoát
                    video.close()
                    return False
            frame = frame.swapaxes(0, 1)  # Đổi trục để phù hợp với Pygame
            frame_surface = pygame.image.frombuffer(frame.tobytes(), (frame.shape[1], frame.shape[0]), "RGB")
            WIN.blit(frame_surface, (0, 0))  # Vẽ frame lên màn hình
            pygame.display.update()  # Cập nhật màn hình
            clock.tick(30)  # Giữ FPS của video ở mức 30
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
        self.image = CAT  # Hình ảnh của mèo
        self.bullets = []  # Danh sách đạn của mèo
        self.last_shot_time = 0  # Thời gian bắn đạn cuối cùng
        self.shield = False  # Trạng thái khiên (True: có khiên, False: không có)
        self.rapid_fire = False  # Trạng thái bắn nhanh (True: bắn nhanh, False: bắn bình thường)
        self.rapid_fire_end_time = 0  # Thời gian kết thúc trạng thái bắn nhanh
        self.special_bullet_hits = 0  # Biến đếm số lần bị bắn trúng đạn đặc biệt của boss

    def draw(self, window):
        if self.shield:  # Nếu có khiên, vẽ bong bóng khiên bao quanh mèo
            window.blit(SHIELD_BUBBLE, (self.x - 20, self.y - 10))
        window.blit(self.image, (self.x, self.y))  # Vẽ mèo
        for bullet in self.bullets:  # Vẽ từng viên đạn của mèo
            bullet.draw(window)

    def move_bullets(self, asteroids, ufos, mini_monsters, boss, score, items, stage):
        new_aliens = []  # Danh sách alien mới sinh ra khi UFO bị phá
        for bullet in self.bullets[:]:  # Duyệt qua từng viên đạn
            bullet.x += BULLET_SPEED  # Di chuyển đạn sang phải
            if bullet.x > WIDTH:  # Nếu đạn ra khỏi màn hình, xóa đạn
                self.bullets.remove(bullet)
            else:
                hit = False  # Biến kiểm tra xem đạn có va chạm hay không
                for asteroid in asteroids[:]:  # Kiểm tra va chạm với thiên thạch
                    if bullet.collide(asteroid):
                        asteroids.remove(asteroid)  # Xóa thiên thạch
                        score += 5  # Cộng 5 điểm
                        if pygame.mixer.get_init():
                            EXPLOSION_SOUND.play()
                        hit = True
                        break
                for ufo in ufos[:]:  # Kiểm tra va chạm với UFO
                    if bullet.collide(ufo):
                        if stage == 2:  # Nếu ở Stage 2, sinh 2 alien khi UFO bị phá
                            new_aliens.append(Alien(ufo.x, ufo.y - 80, x_vel=-UFO_SPEED, y_vel=-ALIEN_SPEED))
                            new_aliens.append(Alien(ufo.x, ufo.y + 80, x_vel=-UFO_SPEED, y_vel=ALIEN_SPEED))
                        ufos.remove(ufo)  # Xóa UFO
                        score += 10  # Cộng 10 điểm
                        if pygame.mixer.get_init():
                            EXPLOSION_SOUND.play()
                        hit = True
                        break
                for monster in mini_monsters[:]:  # Kiểm tra va chạm với quái vật nhỏ
                    if bullet.collide(monster):
                        if stage == 3 and isinstance(monster, MiniMonster):  # Nếu ở Stage 3, sinh vật phẩm
                            item_type = "shield" if monster.type == 1 else "rapid_fire" if monster.type == 2 else "heart"
                            items.append(Item(monster.x, monster.y, item_type))
                        mini_monsters.remove(monster)  # Xóa quái vật nhỏ
                        score += 20  # Cộng 20 điểm
                        if pygame.mixer.get_init():
                            EXPLOSION_SOUND.play()
                        hit = True
                        break
                if boss and bullet.collide(boss):  # Kiểm tra va chạm với boss
                    boss.health -= 1  # Giảm máu boss
                    score += 10  # Cộng 10 điểm
                    if pygame.mixer.get_init():
                            EXPLOSION_SOUND.play()
                    hit = True
                if hit:  # Nếu đạn va chạm, xóa đạn
                    self.bullets.remove(bullet)
        mini_monsters.extend(new_aliens)  # Thêm alien mới vào danh sách quái vật nhỏ
        return score  # Trả về điểm số đã cập nhật

    def shoot(self):
        current_time = pygame.time.get_ticks()  # Lấy thời gian hiện tại
        cooldown = 200 if self.rapid_fire else SHOOT_COOLDOWN  # Thời gian chờ bắn (200ms nếu bắn nhanh, 500ms nếu bình thường)
        if current_time - self.last_shot_time >= cooldown:  # Nếu đủ thời gian chờ
            bullet = Bullet(self.x + self.image.get_width() - 50, self.y + self.image.get_height() // 2 - 52)  # Tạo đạn mới
            self.bullets.append(bullet)  # Thêm đạn vào danh sách
            self.last_shot_time = current_time  # Cập nhật thời gian bắn cuối cùng
        if self.rapid_fire and current_time >= self.rapid_fire_end_time:  # Nếu hết thời gian bắn nhanh
            self.rapid_fire = False  # Tắt trạng thái bắn nhanh

    def collide(self, obj):
        return (
            self.x + self.image.get_width() > obj.x and
            self.x < obj.x + obj.image.get_width() and
            self.y < obj.y + obj.image.get_height() and
            self.y + self.image.get_height() > obj.y
        )

    def activate_item(self, item_type):
        if item_type == "shield":  # Nếu nhặt khiên
            self.shield = True  # Kích hoạt khiên
        elif item_type == "rapid_fire":  # Nếu nhặt vật phẩm bắn nhanh
            self.rapid_fire = True  # Kích hoạt bắn nhanh
            self.rapid_fire_end_time = pygame.time.get_ticks() + 2000  # Đặt thời gian bắn nhanh kéo dài 2 giây
        elif item_type == "heart":  # Nếu nhặt tim
            return 1  # Tăng 1 mạng
        return 0  # Không tăng mạng nếu không phải vật phẩm tim

# Lớp Bullet: đại diện cho đạn của mèo
class Bullet:
    def __init__(self, x, y):
        self.x = x  # Tọa độ x của đạn
        self.y = y  # Tọa độ y của đạn
        self.image = BULLET_IMG  # Hình ảnh của đạn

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
        self.x = random.randint(WIDTH - WIDTH // 3, WIDTH)  # Tọa độ x ngẫu nhiên ở 1/3 bên phải màn hình
        self.y = random.randint(0, HEIGHT // 4)  # Tọa độ y ngẫu nhiên ở 1/4 trên màn hình
        self.image = THIEN_THACH_IMG  # Hình ảnh thiên thạch

    def move(self):
        self.x -= ASTEROID_SPEED  # Di chuyển sang trái
        self.y += ASTEROID_SPEED // 2  # Di chuyển xuống dưới

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

# Lớp Ufo: đại diện cho UFO
class Ufo:
    def __init__(self):
        self.x = WIDTH  # Bắt đầu từ cạnh phải màn hình
        self.y = random.randint(0, HEIGHT - UFO_IMG.get_height())  # Tọa độ y ngẫu nhiên
        self.image = UFO_IMG  # Hình ảnh UFO

    def move(self):
        self.x -= UFO_SPEED  # Di chuyển sang trái

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

# Lớp Alien: đại diện cho alien ở Stage 2
class Alien:
    def __init__(self, x, y, x_vel, y_vel):
        self.x = x  # Tọa độ x
        self.y = y  # Tọa độ y
        self.image = ALIEN_IMG  # Hình ảnh alien
        self.x_vel = x_vel  # Vận tốc ngang
        self.y_vel = y_vel  # Vận tốc dọc

    def move(self):
        self.x += self.x_vel  # Di chuyển ngang
        self.y += self.y_vel  # Di chuyển dọc
        if self.y <= 0:  # Nếu chạm đỉnh màn hình, đổi hướng đi xuống
            self.y = 0
            self.y_vel = ALIEN_SPEED
        elif self.y + self.image.get_height() >= HEIGHT:  # Nếu chạm đáy màn hình, đổi hướng đi lên
            self.y = HEIGHT - self.image.get_height()
            self.y_vel = -ALIEN_SPEED

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

# Lớp MiniMonster: quái vật nhỏ (dùng ở Stage 3)
class MiniMonster:
    def __init__(self, x, y, type):
        self.x = x  # Tọa độ x
        self.y = y  # Tọa độ y
        self.type = type  # Loại quái vật (1: rơi khiên, 2: rơi đạn nhanh, 3: rơi tim)
        self.image = MINI_MONSTER_1 if type == 1 else MINI_MONSTER_2 if type == 2 else MINI_MONSTER_3  # Hình ảnh quái vật
        self.x_vel = -MINI_MONSTER_X_SPEED  # Vận tốc ngang
        self.y_vel = random.choice([-MONSTER_SPEED, MONSTER_SPEED])  # Vận tốc dọc ngẫu nhiên

    def move(self):
        self.x += self.x_vel  # Di chuyển ngang
        self.y += self.y_vel  # Di chuyển dọc
        if self.y <= 0:  # Nếu chạm đỉnh màn hình, đổi hướng đi xuống
            self.y = 0
            self.y_vel = MONSTER_SPEED
        elif self.y + self.image.get_height() >= HEIGHT:  # Nếu chạm đáy màn hình, đổi hướng đi lên
            self.y = HEIGHT - self.image.get_height()
            self.y_vel = -MONSTER_SPEED

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))

# Lớp Item: vật phẩm rơi ra từ quái vật nhỏ (chỉ dùng ở Stage 3)
class Item:
    def __init__(self, x, y, type):
        self.x = x  # Tọa độ x
        self.y = y  # Tọa độ y
        self.type = type  # Loại vật phẩm ("shield", "rapid_fire", "heart")
        self.image = SHIELD_ITEM if type == "shield" else RAPID_FIRE_ITEM if type == "rapid_fire" else HEART_ITEM  # Hình ảnh vật phẩm
        self.speed = -ITEM_SPEED  # Tốc độ di chuyển

    def move(self):
        self.x += self.speed  # Di chuyển sang trái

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
        self.x = x  # Tọa độ x
        self.y = y  # Tọa độ y
        self.image = SPECIAL_BOSS_BULLET if special else BOSS_BULLET_IMG  # Hình ảnh đạn
        self.angle = angle  # Góc di chuyển
        self.speed = speed  # Tốc độ di chuyển
        self.special = special  # Đạn đặc biệt hay không (True: đặc biệt, False: thường)

    def move(self):
        self.x += self.speed * math.cos(self.angle)  # Di chuyển theo trục x
        self.y += self.speed * math.sin(self.angle)  # Di chuyển theo trục y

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
        self.x = random.randint(WIDTH // 2, WIDTH - BOSS_PHASE_1.get_width())  # Tọa độ x ngẫu nhiên ở nửa bên phải màn hình
        self.y = random.randint(0, HEIGHT - BOSS_PHASE_1.get_width())  # Tọa độ y ngẫu nhiên
        self.health = 100  # Máu của boss
        self.max_health = 100  # Máu tối đa
        self.bullets = []  # Danh sách đạn của boss
        self.last_shot_time = 0  # Thời gian bắn đạn cuối cùng
        self.is_dead = False  # Trạng thái chết (True: đã chết, False: còn sống)
        self.fall_speed = 5  # Tốc độ rơi khi chết
        self.x_vel = random.choice([-BOSS_SPEED, BOSS_SPEED])  # Vận tốc ngang ngẫu nhiên
        self.y_vel = random.choice([-BOSS_SPEED, BOSS_SPEED])  # Vận tốc dọc ngẫu nhiên
        self.move_timer = 0  # Bộ đếm để thay đổi hướng di chuyển
        self.time = 0  # Biến để theo dõi thời gian cho chuyển động sóng sin
        self.phase = 1  # Giai đoạn của boss (1 hoặc 2)
        self.image = BOSS_PHASE_1  # Hình ảnh ban đầu (giai đoạn 1)
        self.shooting_phase = True  # True: đang bắn, False: đang nghỉ
        self.shooting_timer = 0  # Đếm thời gian bắn hoặc nghỉ
        self.bullet_count = 0  # Đếm số đạn đã bắn trong một chu kỳ (dùng cho giai đoạn 2)
        self.last_bullet_time = 0  # Thời gian bắn viên đạn cuối cùng

    def move(self):
        if not self.is_dead:  # Nếu boss chưa chết
            self.time += 0.05
            sin_offset = math.sin(self.time) * 50
            self.y += sin_offset * 0.1
            self.x += self.x_vel
            if self.x < WIDTH // 2:  # Nếu chạm nửa bên trái màn hình, đổi hướng
                self.x = WIDTH // 2
                self.x_vel = -self.x_vel
            elif self.x > WIDTH - self.image.get_width():  # Nếu chạm cạnh phải, đổi hướng
                self.x = WIDTH - self.image.get_width()
                self.x_vel = -self.x_vel
            if self.y < 0:  # Nếu chạm đỉnh màn hình, đổi hướng
                self.y = 0
                self.y_vel = -self.y_vel
            elif self.y > HEIGHT - self.image.get_height():  # Nếu chạm đáy màn hình, đổi hướng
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
            self.y += self.fall_speed  # Rơi xuống
            # Không cần giữ lại ở mép dưới nữa, để boss rơi ra khỏi màn hình hoàn toàn

    def shoot(self):
        current_time = pygame.time.get_ticks()  # Lấy thời gian hiện tại
        speed = 5 if self.phase == 1 else 6  # Tốc độ đạn (giai đoạn 1: 5, giai đoạn 2: 6)
        if not self.is_dead:  # Nếu boss chưa chết
            center_x = self.x + self.image.get_width() // 2  # Tọa độ x giữa boss
            center_y = self.y + self.image.get_height() // 2 + 20  # Tọa độ y giữa boss
            if self.phase == 1:  # Giai đoạn 1: bắn 3 viên đạn theo 3 góc khác nhau
                if current_time - self.last_shot_time >= BOSS_SHOOT_COOLDOWN:
                    base_angle = math.pi
                    self.bullets.append(BossBullet(center_x - 100, center_y, base_angle - 0.6, speed))
                    self.bullets.append(BossBullet(center_x - 100, center_y, base_angle, speed))
                    self.bullets.append(BossBullet(center_x - 100, center_y, base_angle + 0.6, speed))
                    self.last_shot_time = current_time
            else:  # Giai đoạn 2: bắn 3 tia đạn cố định, không di chuyển theo boss
                if self.shooting_phase:  # Đang ở trạng thái bắn
                    if self.bullet_count < 5:  # Bắn 5 lần liên tiếp
                        if current_time - self.last_bullet_time >= 100:  # Mỗi lần cách nhau 100ms
                            if self.bullet_count == 0:  # Lưu vị trí ban đầu khi bắt đầu chu kỳ bắn
                                self.fixed_x = center_x - 100  # Tọa độ x cố định
                                self.fixed_y = center_y       # Tọa độ y cố định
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
                        self.bullet_count = 0  # Reset số đạn đã bắn
                else:  # Đang ở trạng thái nghỉ
                    self.shooting_timer += 1
                    if self.shooting_timer >= 120:  # Nghỉ 2 giây (120 khung hình tại 60 FPS)
                        self.shooting_phase = True  # Chuyển sang trạng thái bắn
                        self.shooting_timer = 0

    def draw(self, window):
        # Chỉ vẽ boss và thanh máu nếu boss chưa rơi ra khỏi màn hình hoàn toàn
        if self.y < HEIGHT + 10:  # +10 để đảm bảo thanh máu cũng biến mất hoàn toàn
            window.blit(self.image, (self.x, self.y))  # Vẽ boss
            for bullet in self.bullets:  # Vẽ đạn của boss
                bullet.draw(window)
            # Vẽ thanh máu (di chuyển cùng boss)
            health_bar_width = self.image.get_width()  # Chiều rộng thanh máu
            health_ratio = self.health / self.max_health  # Tỷ lệ máu còn lại
            pygame.draw.rect(window, RED, (self.x, self.y - 10, health_bar_width, 10))  # Thanh máu nền (màu đỏ)
            pygame.draw.rect(window, GREEN, (self.x, self.y - 10, health_bar_width * health_ratio, 10))  # Thanh máu hiện tại (màu xanh)

# Hàm reset_game: đặt lại trạng thái trò chơi
def reset_game():
    return {
        "lives": 5,  # Số mạng ban đầu
        "score": 0,  # Điểm số ban đầu
        "cat": Cat(50, HEIGHT // 2),  # Tạo mèo mới ở vị trí ban đầu
        "asteroids": [],  # Danh sách thiên thạch rỗng
        "ufos": [],  # Danh sách UFO rỗng
        "mini_monsters": [],  # Danh sách quái vật nhỏ rỗng
        "items": [],  # Danh sách vật phẩm rỗng
        "boss": None,  # Boss ban đầu là None
        "spawn_timer": pygame.time.get_ticks(),  # Bộ đếm thời gian sinh đối tượng
        "game_over": False,  # Trạng thái game over ban đầu
        "stage": 1,  # Giai đoạn ban đầu
    }

# Hàm main_menu: hiển thị màn hình chính (Main Menu)
def main_menu():
    clock = pygame.time.Clock()  # Tạo đồng hồ để điều khiển FPS
    run = True  # Biến điều khiển vòng lặp
    start_button_1 = pygame.Rect(WIDTH // 2 - 170, HEIGHT // 2 + 85, 200, 50)  # Tạo nút "START"
    start_button_2 = pygame.Rect(WIDTH // 2 - 175, HEIGHT // 2 + 80, 210, 60 )  # Tạo nút "START"

    while run:
        clock.tick(FPS)  # Giới hạn FPS
        for event in pygame.event.get():  # Xử lý sự kiện
            if event.type == pygame.QUIT:  # Nếu nhấn nút thoát
                return False
            if event.type == pygame.MOUSEBUTTONDOWN:  # Nếu nhấn chuột
                if start_button_1.collidepoint(event.pos):  # Nếu nhấn vào nút "START"
                    return True
            if event.type == pygame.KEYDOWN:  # Nếu nhấn phím
                if event.key == pygame.K_RETURN:  # Nếu nhấn Enter
                    return True

        WIN.blit(MENU_BACKGROUND, (0, 0))  # Vẽ nền màn hình chính
        title_label_1 = TITLE_FONT.render("UNICAT", 1, DARK_BLUE)  # Tạo văn bản tiêu đề
        title_label_2 = TITLE_FONT.render("ADVENTURE", 1, DARK_BLUE)  # Tạo văn bản tiêu đề
        WIN.blit(title_label_1, (WIDTH // 2 - title_label_1.get_width() // 2 - 225, HEIGHT // 2 - 100))  # Vẽ tiêu đề
        WIN.blit(title_label_2, (WIDTH // 2 - title_label_2.get_width() // 2 - 148, HEIGHT // 2 - 20))  # Vẽ tiêu đề
        pygame.draw.rect(WIN, BLACK, start_button_2)  # Vẽ nút "START"
        pygame.draw.rect(WIN, PINK, start_button_1)  # Vẽ nút "START"
        start_label = BUTTON_FONT.render("START", 1, WHITE)  # Tạo văn bản "START"
        WIN.blit(start_label, (start_button_1.x + (start_button_1.width - start_label.get_width()) // 2 ,
                                start_button_1.y + (start_button_1.height - start_label.get_height()) // 2 ))  # Vẽ văn bản "START"
        pygame.display.update()  # Cập nhật màn hình

    return False

# Hàm main: chạy trò chơi chính
def main():
    clock = pygame.time.Clock()  # Tạo đồng hồ để điều khiển FPS
    run = True  # Biến điều khiển vòng lặp chính
    while run:  # Vòng lặp chính để cho phép quay lại màn hình chính
        if not main_menu():  # Hiển thị màn hình chính, nếu trả về False thì thoát game
            run = False
            break

        if not play_intro_video():  # Nếu phát video thất bại hoặc người dùng thoát
            run = False
            break

        game_state = reset_game()  # Khởi tạo trạng thái game
        lives = game_state["lives"]  # Số mạng
        score = game_state["score"]  # Điểm số
        cat = game_state["cat"]  # Đối tượng mèo
        asteroids = game_state["asteroids"]  # Danh sách thiên thạch
        ufos = game_state["ufos"]  # Danh sách UFO
        mini_monsters = game_state["mini_monsters"]  # Danh sách quái vật nhỏ
        items = game_state["items"]  # Danh sách vật phẩm
        boss = game_state["boss"]  # Đối tượng boss
        spawn_timer = game_state["spawn_timer"]  # Bộ đếm thời gian sinh đối tượng
        game_over = game_state["game_over"]  # Trạng thái game over
        stage = game_state["stage"]  # Giai đoạn hiện tại
        boss_spawned = False  # Biến kiểm tra xem boss đã được sinh ra chưa
        show_winner_screen = False  # Biến để hiển thị màn hình chiến thắng sau video
        game_over_sound_played = False  # Biến để kiểm tra xem âm thanh game over đã phát chưa

        # Hàm redraw_window: vẽ lại toàn bộ màn hình game
        def redraw_window():
            if show_winner_screen:  # Nếu hiển thị màn hình chiến thắng
                WIN.blit(ENDING_WINNER_BACKGROUND, (0, 0))  # Vẽ nền chiến thắng
                result_label = GAME_OVER_FONT.render("WINNER!", 1, YELLOW)  # Tạo chữ "WINNER!"
                final_score_label = MAIN_FONT.render(f"FINAL SCORE: {score}", 1, WHITE)  # Tạo văn bản điểm số cuối
                back_label = MAIN_FONT.render("Press B to return to Menu", 1, WHITE)  # Tạo chữ hướng dẫn về menu
                restart_label = MAIN_FONT.render("Press R to restart", 1, WHITE)  # Tạo chữ hướng dẫn chơi lại
                WIN.blit(result_label, (WIDTH // 2 - result_label.get_width() // 2 - 130, HEIGHT // 2 - 50))  # Vẽ chữ "WINNER!"
                WIN.blit(final_score_label, (WIDTH // 2 - final_score_label.get_width() // 2 - 140, HEIGHT // 2 + 20))  # Vẽ điểm số cuối
                WIN.blit(back_label, (WIDTH // 2 - back_label.get_width() // 2 - 140, HEIGHT // 2 + 60))  # Vẽ hướng dẫn về menu
                WIN.blit(restart_label, (WIDTH // 2 - restart_label.get_width() // 2 - 140, HEIGHT // 2 + 100))  # Vẽ hướng dẫn chơi lại
            else:  # Nếu đang chơi hoặc game over
                if stage == 1:  # Nếu ở Stage 1, vẽ nền Stage 1
                    WIN.blit(BACKGROUND_STAGE_1, (0, 0))
                elif stage == 2:  # Nếu ở Stage 2, vẽ nền Stage 2
                    WIN.blit(BACKGROUND_STAGE_2, (0, 0))
                else:  # Nếu ở Stage 3, vẽ nền Stage 3
                    WIN.blit(BACKGROUND_STAGE_3, (0, 0))
                for i in range(lives):  # Vẽ số mạng (trái tim) ở góc trên bên trái
                    WIN.blit(HEART_IMG, (3 + i * 35, 20))
                score_label = MAIN_FONT.render(f"Score: {score}", 1, WHITE)  # Tạo văn bản điểm số
                stage_label = MAIN_FONT.render(f"Stage: {stage}", 1, WHITE)  # Tạo văn bản giai đoạn
                WIN.blit(score_label, (10, 60))  # Vẽ điểm số
                WIN.blit(stage_label, (WIDTH - stage_label.get_width() - 10, 20))  # Vẽ giai đoạn
                cat.draw(WIN)  # Vẽ mèo
                for asteroid in asteroids:  # Vẽ thiên thạch
                    asteroid.draw(WIN)
                for ufo in ufos:  # Vẽ UFO
                    ufo.draw(WIN)
                for monster in mini_monsters:  # Vẽ quái vật nhỏ
                    monster.draw(WIN)
                for item in items:  # Vẽ vật phẩm
                    item.draw(WIN)
                if boss:  # Nếu có boss, vẽ boss
                    boss.draw(WIN)
                if game_over:  # Nếu game over (bất kể stage nào)
                    result_label = GAME_OVER_FONT.render("GAME OVER!", 1, RED)  # Tạo chữ "GAME OVER!"
                    final_score_label = MAIN_FONT.render(f"FINAL SCORE: {score}", 1, WHITE)  # Tạo văn bản điểm số cuối
                    back_label = MAIN_FONT.render("Press B to return to Menu", 1, WHITE)  # Tạo chữ hướng dẫn về menu
                    restart_label = MAIN_FONT.render("Press R to restart", 1, WHITE)  # Tạo chữ hướng dẫn chơi lại
                    WIN.blit(result_label, (WIDTH // 2 - result_label.get_width() // 2, HEIGHT // 2 - 50))  # Vẽ chữ "GAME OVER!"
                    WIN.blit(final_score_label, (WIDTH // 2 - final_score_label.get_width() // 2, HEIGHT // 2 + 20))  # Vẽ điểm số cuối
                    WIN.blit(back_label, (WIDTH // 2 - back_label.get_width() // 2, HEIGHT // 2 + 60))  # Vẽ hướng dẫn về menu
                    WIN.blit(restart_label, (WIDTH // 2 - restart_label.get_width() // 2, HEIGHT // 2 + 100))  # Vẽ hướng dẫn chơi lại
            pygame.display.update()  # Cập nhật màn hình

        # Vòng lặp game chính
        game_running = True
        while game_running:
            clock.tick(FPS)  # Giới hạn FPS
            redraw_window()  # Vẽ lại màn hình

            if not game_over and not show_winner_screen:  # Nếu đang chơi
                for event in pygame.event.get():  # Xử lý sự kiện
                    if event.type == pygame.QUIT:  # Nếu nhấn nút thoát
                        game_running = False
                        run = False

                # Điều khiển di chuyển của mèo
                keys = pygame.key.get_pressed()
                if keys[pygame.K_UP] and cat.y - CAT_SPEED > 0:  # Di chuyển lên nếu chưa chạm đỉnh màn hình
                    cat.y -= CAT_SPEED
                if keys[pygame.K_DOWN] and cat.y + cat.image.get_height() + CAT_SPEED <= HEIGHT:  # Di chuyển xuống nếu chưa chạm đáy màn hình
                    cat.y += CAT_SPEED
                if keys[pygame.K_SPACE]:  # Bắn đạn khi nhấn phím Space
                    cat.shoot()

                # Quản lý giai đoạn game dựa trên điểm số
                if score < STAGE_1_SCORE:  # Stage 1: chỉ có thiên thạch
                    stage = 1
                    if pygame.time.get_ticks() - spawn_timer > 1000:  # Sinh thiên thạch mỗi 1 giây
                        asteroids.append(Asteroid())
                        spawn_timer = pygame.time.get_ticks()
                elif score < STAGE_2_SCORE:  # Stage 2: có thiên thạch và UFO
                    stage = 2
                    if pygame.time.get_ticks() - spawn_timer > 1500:  # Sinh thiên thạch và UFO mỗi 1.5 giây
                        asteroids.append(Asteroid())
                        ufos.append(Ufo())
                        spawn_timer = pygame.time.get_ticks()
                else:  # Stage 3: có boss và quái vật nhỏ
                    stage = 3
                    if not boss_spawned:  # Nếu chưa sinh boss
                        boss = Boss()
                        boss_spawned = True
                    if pygame.time.get_ticks() - spawn_timer > 2000:  # Sinh quái vật nhỏ mỗi 2 giây
                        monster_type = random.randint(1, 3)
                        mini_monsters.append(MiniMonster(WIDTH, random.randint(0, HEIGHT - 50), monster_type))
                        spawn_timer = pygame.time.get_ticks()

                # Di chuyển đạn của mèo và cập nhật điểm số
                score = cat.move_bullets(asteroids, ufos, mini_monsters, boss, score, items, stage)

                # Di chuyển và kiểm tra va chạm với thiên thạch
                for asteroid in asteroids[:]:
                    asteroid.move()
                    if cat.collide(asteroid):  # Nếu mèo va chạm với thiên thạch
                        lives -= 1 if not cat.shield else 0  # Giảm mạng nếu không có khiên
                        if pygame.mixer.get_init():
                            HIT_SOUND.play()
                        cat.shield = False if cat.shield else cat.shield  # Tắt khiên nếu có
                        asteroids.remove(asteroid)  # Xóa thiên thạch
                    elif asteroid.x < -asteroid.image.get_width():  # Nếu thiên thạch ra khỏi màn hình
                        asteroids.remove(asteroid)

                # Di chuyển và kiểm tra va chạm với UFO
                for ufo in ufos[:]:
                    ufo.move()
                    if cat.collide(ufo):  # Nếu mèo va chạm với UFO
                        lives -= 1 if not cat.shield else 0  # Giảm mạng nếu không có khiên
                        if pygame.mixer.get_init():
                            HIT_SOUND.play()
                        cat.shield = False if cat.shield else cat.shield  # Tắt khiên nếu có
                        ufos.remove(ufo)  # Xóa UFO
                    elif ufo.x < -ufo.image.get_width():  # Nếu UFO ra khỏi màn hình
                        ufos.remove(ufo)

                # Di chuyển và kiểm tra va chạm với quái vật nhỏ
                for monster in mini_monsters[:]:
                    monster.move()
                    if cat.collide(monster):  # Nếu mèo va chạm với quái vật nhỏ
                        lives -= 1 if not cat.shield else 0  # Giảm mạng nếu không có khiên
                        if pygame.mixer.get_init():
                            HIT_SOUND.play()
                        cat.shield = False if cat.shield else cat.shield  # Tắt khiên nếu có
                        mini_monsters.remove(monster)  # Xóa quái vật nhỏ
                    elif monster.x < -monster.image.get_width():  # Nếu quái vật nhỏ ra khỏi màn hình
                        mini_monsters.remove(monster)

                # Di chuyển và kiểm tra va chạm với vật phẩm
                for item in items[:]:
                    item.move()
                    if cat.collide(item):  # Nếu mèo nhặt được vật phẩm
                        lives += cat.activate_item(item.type)  # Kích hoạt vật phẩm (có thể tăng mạng)
                        items.remove(item)  # Xóa vật phẩm
                    elif item.x < -item.image.get_width():  # Nếu vật phẩm ra khỏi màn hình
                        items.remove(item)

                # Quản lý boss
                if boss:
                    boss.move()  # Di chuyển boss
                    boss.shoot()  # Boss bắn đạn
                    for bullet in boss.bullets[:]:  # Di chuyển và kiểm tra va chạm với đạn của boss
                        bullet.move()
                        if cat.collide(bullet):  # Nếu mèo va chạm với đạn của boss
                            if not cat.shield:  # Nếu mèo không có khiên
                                if stage == 3 and boss.phase == 2 and bullet.special:  # Nếu ở Stage 3, giai đoạn 2, và là đạn đặc biệt
                                    cat.special_bullet_hits += 1  # Tăng số lần bị bắn trúng đạn đặc biệt
                                    if cat.special_bullet_hits >= 5:  # Nếu bị bắn trúng 5 viên đạn đặc biệt
                                        lives -= 2  # Chỉ giảm 2 mạng
                                        if pygame.mixer.get_init():
                                            HIT_SOUND.play()
                                        cat.special_bullet_hits = 0  # Reset bộ đếm
                                else:  # Nếu không phải Stage 3 giai đoạn 2 hoặc không phải đạn đặc biệt
                                    lives -= 1  # Giảm 1 mạng
                                    if pygame.mixer.get_init():
                                        HIT_SOUND.play()
                            cat.shield = False if cat.shield else cat.shield  # Tắt khiên nếu có
                            boss.bullets.remove(bullet)  # Xóa đạn
                        elif bullet.x < 0 or bullet.y < 0 or bullet.y > HEIGHT:  # Nếu đạn ra khỏi màn hình
                            boss.bullets.remove(bullet)
                    if boss.health <= 0 and not boss.is_dead:  # Nếu boss hết máu
                        boss.is_dead = True  # Đánh dấu boss đã chết
                    if boss.is_dead and boss.y >= HEIGHT + boss.image.get_height():  # Nếu boss rơi hoàn toàn ra khỏi màn hình
                        if play_ending_video():  # Phát video kết thúc
                            show_winner_screen = True  # Hiển thị màn hình chiến thắng sau video
                        else:
                            game_running = False  # Nếu thoát video thì thoát game
                            run = False

                if lives <= 0 and not game_over_sound_played:  # Nếu hết mạng và âm thanh game over chưa phát
                    if pygame.mixer.get_init():
                        pygame.mixer.music.stop()  # Dừng nhạc nền
                        GAME_OVER_SOUND.play()  # Phát âm thanh game over một lần
                        game_over_sound_played = True  # Đánh dấu đã phát âm thanh
                    game_over = True  # Kết thúc game (thua)

            else:  # Nếu game over hoặc hiển thị màn hình chiến thắng
                for event in pygame.event.get():  # Xử lý sự kiện
                    if event.type == pygame.QUIT:  # Nếu nhấn nút thoát
                        game_running = False
                        run = False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_r:  # Nếu nhấn phím R (khởi động lại game)
                            pygame.mixer.stop()  # Dừng tất cả âm thanh đang phát (bao gồm GAME_OVER_SOUND)
                            pygame.mixer.music.play(-1)  # Phát lại nhạc nền
                            game_state = reset_game()  # Khởi động lại game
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
                            game_over_sound_played = False  # Reset để âm thanh game over có thể phát lại khi thua lần nữa
                        elif event.key == pygame.K_b:  # Nếu nhấn phím B (quay lại menu)
                            pygame.mixer.stop()  # Dừng tất cả âm thanh đang phát (bao gồm GAME_OVER_SOUND)
                            pygame.mixer.music.play(-1)  # Phát lại nhạc nền
                            game_running = False  # Thoát vòng lặp game để quay lại main_menu()

    pygame.quit()  # Thoát Pygame khi kết thúc game

main()  # Chạy game