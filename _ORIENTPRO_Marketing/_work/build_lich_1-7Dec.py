import json,datetime
b=json.load(open('/tmp/bcap.json'))
L=b['links']; L['VizMath']='https://apps.apple.com/us/app/id6822687291'; L['OrigamiLearn']='https://apps.apple.com/us/app/id6817002288'
GP='https://play.google.com/store/apps/details?id=com.orientpro.mapzo'
K='Kho_Video_MAPZO_2026-11-29/'; B='Kho_Video_2026-11-17/'
M={
'M01':dict(f=K+'M01_MAPZO_CityGame.mp4',hook="Your city, but it's a video game",tt="MAPZO | Your city, but it's a video game. Real turn-by-turn GPS, rivers of lava on your commute and night worlds that glow after sunset. Which world would you drive in? Free on Google Play. #gps #roadtrip #gaming #android #carsoftiktok #MAPZO",tag="gps"),
'M02':dict(f=K+'M02_MAPZO_3Reasons.mp4',hook="3 reasons to ditch your boring map app",tt="MAPZO | 3 reasons to ditch your boring map app. 1. 27 worlds, one for every mood. 2. Drive as a pixel racer or a rubber duck. 3. Turn the drive into a TikTok. Save this for your next road trip. Free on Google Play. #roadtrip #gps #androidapps #pixelart #gaming #MAPZO",tag="roadtrip"),
'M03':dict(f=K+'M03_MAPZO_POVPoll.mp4',hook="POV: your Monday commute is a game level",tt="MAPZO | POV: your commute is a game level. Lava Forge, Coral Reef or Neon Night? Real GPS with spoken turns under the skin. Comment A, B or C. Free on Google Play. #commute #gps #gaming #androidapps #retrogaming #MAPZO",tag="gaming"),
'M04':dict(f=K+'M04_MAPZO_Tilt3D.mp4',hook="27 map worlds. One real GPS.",tt="MAPZO | 27 map worlds. One real GPS. 3D buildings in every world, spoken turns, your speed next to the limit and auto reroute. Which world first? Free on Google Play. #gps #navigation #androidapps #3dmap #gaming #MAPZO",tag="navigation"),
'M05':dict(f=K+'M05_MAPZO_BeforeAfter.mp4',hook="Gray map vs MAPZO",tt="MAPZO | Gray map vs MAPZO. Same route, but a neon night world or a jungle quest. Same real turn-by-turn GPS. Which one are you driving tonight? Free on Google Play. #gps #roadtrip #synthwave #androidapps #gaming #MAPZO",tag="gps"),
'M06':dict(f=K+'M06_MAPZO_OwnWorld.mp4',hook="Make a map out of your own photos",tt="MAPZO | Make a map out of your own photos. World Studio turns your photos into the ground, water and buildings, and your car, pet or face becomes the pointer. What would your world look like? Free on Google Play. #diy #customization #gps #androidapps #gaming #MAPZO",tag="customization"),
'M07':dict(f=K+'M07_MAPZO_RoadTripVideo.mp4',hook="Holiday road trip? Make it a game video",tt="MAPZO | Holiday road trip? Make it a game video. Replay the drive with music and stats in 9:16, guidance keeps going with the screen off, and no account needed. Tag who's riding shotgun. Free on Google Play. #roadtrip #holidaytravel #gps #androidapps #gaming #MAPZO",tag="roadtrip"),
}
def mz(k):
  m=M[k]
  return dict(app='MAPZO',file=m['f'],tiktok=m['tt'],
   yt_title=f"{m['hook']} | MAPZO #shorts #{m['tag']}",
   yt_desc=m['tt'].replace(' Free on Google Play.','')+f"\n\nGet MAPZO free on Google Play: {GP}\nMore ORIENTPRO apps: https://orlproducts.com\nAlways follow traffic laws and keep your eyes on the road.",
   fb=m['tt'].replace('Free on Google Play.','Search "MAPZO" on Google Play.'),link=GP)
def bv(fn,app):
  c=b['cap'][fn]; tail=b['fb'][fn]
  i=c.index(' #'); body,tags=c[:i],c[i+1:]
  return dict(app=app,file=B+app+'/'+fn,tiktok=c,yt_title=b['yt'][fn],
   yt_desc=f"{body} {tags}\n\nDownload on the App Store: {L[app]}\nMore ORIENTPRO apps: https://orlproducts.com",
   fb=f"{body} {tail.split('.')[0]}. {tags}",link=L[app])
W=dict(tt=('1PM','8PM'),yt=('12PM','8PM'),fb=('12PM','8PM'))
days=[
 ('Tue 1/12','2026-12-01',mz('M01'),bv('B_19_VideoUpscale_Tilt3D.mp4','VideoUpscale'),W),
 ('Wed 2/12','2026-12-02',mz('M02'),bv('B_16_OrigamiLearn_POVPoll.mp4','OrigamiLearn'),W),
 ('Thu 3/12','2026-12-03',mz('M03'),bv('B_09_Auroline_POVPoll.mp4','Auroline'),W),
 ('Fri 4/12','2026-12-04',mz('M04'),bv('B_13_Bumpline_POVPoll.mp4','Bumpline'),dict(tt=('6PM','8PM'),yt=('4PM','7PM'),fb=('12PM','6PM'))),
 ('Sat 5/12','2026-12-05',mz('M05'),bv('B_10_Somavue_POVPoll.mp4','Somavue'),dict(tt=('3PM','5PM'),yt=('11AM','7PM'),fb=(None,'12PM'))),
 ('Sun 6/12','2026-12-06',mz('M06'),bv('B_24_OrigamiLearn_Tilt3D.mp4','OrigamiLearn'),dict(tt=('1PM','8PM'),yt=('5PM','8PM'),fb=(None,'12PM'))),
 ('Mon 7/12','2026-12-07',mz('M07'),bv('B_15_VizMath_POVPoll.mp4','VizMath'),W),
]
def vn(date,et):
  h=int(et[:-2])%12+(12 if et.endswith('PM') else 0)
  return datetime.datetime.fromisoformat(date)+datetime.timedelta(hours=h+12)
posts=[]
for lab,date,mzp,other,tm in days:
  for ch in ['tt','yt','fb']:
    o,m_=tm[ch]
    if o: posts.append(dict(ch=ch,et=f'{lab} {o} ET',vn=vn(date,o).isoformat(),**other))
    posts.append(dict(ch=ch,et=f'{lab} {m_} ET',vn=vn(date,m_).isoformat(),**mzp))
json.dump(posts,open('Tuan03_30Nov-06Dec/lich_1-7Dec.json','w'),ensure_ascii=False,indent=1)
names={'tt':'TikTok @orient_pro26','yt':'YouTube Shorts','fb':'Facebook Reel (Orient Pro)'}
out=['# Lịch đăng 1–7/12/2026 (ET) — MAPZO + 7 app','','MAPZO: '+GP,'','Mỗi kênh 2 bài/ngày (Facebook T7, CN: 1 bài): 1 MAPZO + 1 app khác. TikTok: thêm nhạc thư viện, tắt âm gốc. Sau khi lên: bình luận link (YouTube ghim).','']
for ch in ['tt','yt','fb']:
  out+=[f'## {names[ch]}','','| ET | Giờ VN | App | File | Caption / Tiêu đề |','|---|---|---|---|---|']
  for p in posts:
    if p['ch']!=ch: continue
    c=p['yt_title'] if ch=='yt' else (p['tiktok'] if ch=='tt' else p['fb'])
    c=c.replace('|','\\|'); v=p['vn'][5:16].replace('T',' ')
    out.append(f"| {p['et']} | {v} | {p['app']} | {p['file']} | {c} |")
  out.append('')
open('Tuan03_30Nov-06Dec/Lich_dang_1-7Dec.md','w').write('\n'.join(out))
print(len(posts))
