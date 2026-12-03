# Бастапқы медиа файлдарынан *.js жасайды (base64). Жоба папкасының түберінен іске қос:
#   python build_media.py <бастапқы медиа папкасы>
# Бастапқы папкада photos/, assets/, models/bracelets.glb, videos/, music/ болуы керек.
import base64,json,os,sys
src=sys.argv[1] if len(sys.argv)>1 else 'source-media'
def js(entries,out):
    with open(out,'w') as f:
        for key,mime,path in entries:
            f.write('window.__A[%s]=[%s,"%s"];\n'%(json.dumps(key),json.dumps(mime),base64.b64encode(open(os.path.join(src,path),'rb').read()).decode()))
js([(f'photos/p{i}.jpg','image/jpeg',f'photos/p{i}.jpg') for i in range(1,12)],'photos.js')
js([('assets/card.png','image/png','assets/card.png'),('assets/carpet.jpg','image/jpeg','assets/carpet.jpg'),('models/bracelets.json','model/gltf-binary','models/bracelets.glb')],'extras.js')
js([('models/figure.json','model/gltf-binary','models/figure.glb')],'figure.js')
js([('models/picture.json','model/gltf-binary','models/picture.glb')],'picture.js')
for i in range(1,4):
    js([(f'videos/v{i}.mp4','video/mp4',f'videos/v{i}.mp4')],f'video-{i}.js')
    js([(f'music/m{i}.mp3','audio/mpeg',f'music/m{i}.mp3')],f'music-{i}.js')
js([('videos/v4.mp4','video/mp4','videos/v4.mp4')],'video-4.js')
js([('assets/start-bg.jpg','image/jpeg','assets/start-bg.jpg')],'start-bg.js')
print('дайын')
