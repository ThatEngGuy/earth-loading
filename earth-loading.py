import pygame, time, json, requests, threading, os, traceback, random
from pyWikiCommons import pyWikiCommons
global imagefile, imagecaption
global elipses
elipses = ""

pygame.init()
pygame.font.init()
width = 800
height = 600
white = (255, 255, 255)
black = (0, 0, 0)
window = pygame.display.set_mode((width, height))
pygame.mixer.music.load('song.mp3')
pygame.mixer.music.play(-1)
font = pygame.font.SysFont("Arial", 32)
captionfont = pygame.font.SysFont("Arial", 12)
pygame.display.set_caption("Earth loading screen")
global instanceid
instanceid = random.randint(10000000, 99999999)
debug = False
if not debug:
    def print(b):
        return
# I don't want to spam Wikipedia but I'm not sure if there's a better way unfortunately :/

def download_image():
    global imagefile, imagecaption, instanceid
    while True:
        try:
            headers = {"User-Agent":f"earth-loading-bot/0.1.2 [instance ID {instanceid}] (https://github.com/ThatEngGuy/earth-loading; kevinhensley1944@gmail.com) requests/2.34.2"}
            print(f"headers: {headers}")
            image_json_request = requests.get("https://commons.wikimedia.org/w/api.php?action=query&list=random&rnnamespace=6&rnlimit=1&format=json", headers=headers)
            image_json = image_json_request.text
            print(image_json)
            time.sleep(2)
            title = json.loads(image_json)['query']['random'][0]['title']
            pyWikiCommons.download_commons_image(title, "./")
            time.sleep(2)
            image_caption_request = requests.get(f"https://commons.wikimedia.org/w/api.php?action=query&titles={title}&prop=imageinfo&iiprop=extmetadata&format=json", headers=headers)
            image_caption_json = image_caption_request.text
            captiontemp = json.loads(image_caption_json)
            print(f"captiontemp {captiontemp}")
            tempholder = list(captiontemp['query'].values())[0]
            print(f"tempholder {tempholder}")
            caption = list(list(tempholder.values())[0].values())[4][0]['extmetadata']['ImageDescription']['value']
            time.sleep(1)
            imagecaption = caption
            imagefile = title
            print(f"caption '{imagecaption}'")
        except Exception:
            traceback.print_exc()
        

def elipses_manager():
    global elipses
    time.sleep(1)
    if elipses == "...":
        elipses = ""
    else:
        elipses += "."

download_handler = threading.Thread(target=download_image)
download_handler.start()

running = True
while running:
    try:
        window.fill(white)
        elipses_manager()
        loading = font.render(f'Please wait, loading{elipses}', False, black)
        loadingrect = loading.get_rect()
        loadingrect.topleft = (15, height - 50)
        window.blit(loading, loadingrect)
        image = pygame.image.load(imagefile).convert_alpha()
        res = image.get_size()
        res = (res[0] / 8, res[1] / 8)
        image = pygame.transform.scale(image, res)
        image_rect = image.get_rect()
        image_rect.center = (width / 2, height / 2)
        caption = captionfont.render(imagecaption, False, black)
        captionrect = caption.get_rect(center = (image_rect.midbottom[0], image_rect.midbottom[1] + 15))
        window.blit(image, image_rect)
        window.blit(caption, captionrect)
        pygame.display.update()
    except Exception:
        traceback.print_exc()


