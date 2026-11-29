import sys, os, json
sys.path.insert(0,'/home/claude/molly-posts/european-christmas-markets/state')
from PIL import Image, ImageFilter, ImageEnhance
import make_post
from carousels_w5 import CAROUSELS
M='/home/claude/ecm/music/'
tracks=['markets_jingle_bells_bells.wav','markets_bright_bells.wav','markets_warm_accordion.wav','markets_we_wish_musicbox.wav','markets_deck_the_halls_bells.wav','markets_jingle_bells_musicbox.wav','markets_bright_accordion.wav']
jobs=[]
for c,t in zip(CAROUSELS,tracks):
    k=c['key']; os.makedirs(f'carv_video/{k}/v',exist_ok=True); fr=[]
    for i in range(1,7):
        s=Image.open(f'carv_video/{k}/{i}.jpg').convert('RGB')
        bg=ImageEnhance.Brightness(s.resize((1080,1920)).filter(ImageFilter.GaussianBlur(30))).enhance(.45)
        bg.paste(s,(0,230)); p=f'carv_video/{k}/v/{i}.png'; bg.save(p); fr.append(p)
    make_post.video(fr, M+t, f'carv_video/{k}/video.mp4', per=2.5, xf=0.5)
    jobs.append([os.path.abspath(f'carv_video/{k}/video.mp4'), c['vo']]); print(k,t)
json.dump(jobs,open('car_vo_jobs.json','w'),ensure_ascii=False)
