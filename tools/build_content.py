"""Deterministic Christmas artwork compiler. No third-party dependencies."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PALETTE = ['000000','f7f5e8','f44358','16b77a','ffc857','ad7046','56ceef','743d2b','ffb6a3','94a9cd','a675ff']
def canvas(): return [['0'] * 16 for _ in range(7)]
def stamp(c, rows, x=0, y=0):
    for j,row in enumerate(rows):
        for i,v in enumerate(row):
            if 0 <= x+i < 16 and 0 <= y+j < 7 and v != '.': c[y+j][x+i] = v
    return c
def frame(c): return ''.join(''.join(r) for r in c)
def build():
    result=[]
    def add(key,name,frames,ms=180,loops=4):
        result.append({'id':key,'name':name,'file':key+'.json','loops':loops})
        return {'schema':1,'width':16,'height':7,'palette':PALETTE,'duration_ms':ms,'frames':[frame(c) for c in frames]}
    data={}
    deer=[]
    for t in range(12):
        c=canvas(); x=2+(t//4)%3
        stamp(c,['......5.5...','.......55...','.......512..','..5555555...','.55555555...','..5....5....' if t%2 else '...5..5.....','.5......5...' if t%2 else '...5..5.....'],x)
        deer.append(c)
    data['rudolph']=add('rudolph','Rodolfo',deer,130,3)
    trees=[]
    for t in range(6):
        c=stamp(canvas(),['.......4........','......333.......','.....33333......','......333.......','....3333333.....','...333333333....','.......5........'])
        for i,(x,y) in enumerate([(7,2),(6,3),(5,4),(9,4),(4,5),(8,5),(10,5)]): c[y][x]=str([2,4,6][(i+t)%3])
        trees.append(c)
    data['tree']=add('tree','Árbol de Navidad',trees,320,3)
    santas=[]
    for t in range(4):
        c=stamp(canvas(),['.....2221.......','....22222.......','....18881.......','....11111.......','...2222222......','....22722.......','....77.77.......'])
        stamp(c,['1','2'],10,3 if t%2 else 4)
        santas.append(c)
    data['santa']=add('santa','Santa Claus',santas,250,6)
    snow=[]
    for t in range(14):
        c=canvas()
        for i in range(12): c[(i*3+t)%7][(i*7+t//4)%16]='6' if i%3 else '1'
        stamp(c,['.1.','111','.1.'],(t//2)%13,(t%9)-2)
        snow.append(c)
    data['snow']=add('snow','Copos de nieve',snow,180,3)
    gifts=[]
    for t in range(4):
        c=stamp(canvas(),['................','...4.4....6.6...','....4......6....','..22422..aa6aa..','..44444..66666..','..22422..aa6aa..','..22422..aa6aa..'])
        c[t%2][12]='4'; c[(t+1)%2][2]='1'
        gifts.append(c)
    data['gifts']=add('gifts','Regalos',gifts,300,5)
    men=[]
    for t in range(4):
        c=stamp(canvas(),['......777.......','.....77777......','......191.......','......114.......','...5.12221.5....','....1119111.....','....1111111.....'])
        c[3 if t%2 else 4][3]='5'; men.append(c)
    data['snowman']=add('snowman','Muñeco de nieve',men,300,5)
    font={
      '¡':['1','0','1','1','1'], '!':['1','1','1','0','1'],
      'F':['111','100','110','100','100'], 'e':['000','111','111','100','111'],
      'l':['10','10','10','10','11'], 'i':['1','0','1','1','1'],
      'z':['000','111','001','010','111'], ' ':['00']*5,
      'N':['1001','1101','1101','1011','1001'], 'a':['000','110','001','111','111'],
      'v':['000','101','101','101','010'], 'd':['001','001','111','101','111']}
    text='¡Feliz Navidad!'
    rows=['0'*16 for _ in range(7)]
    for ch in text:
        glyph=font[ch]; width=len(glyph[0])
        for y in range(7): rows[y]+= (glyph[y-1].replace('1','4') if 1<=y<=5 else '0'*width)+'0'
    rows=[r+'0'*16 for r in rows]
    scroll=[[list(r[x:x+16]) for r in rows] for x in range(len(rows[0])-15)]
    data['message']=add('message',text,scroll,100,1)
    return {'schema':1,'version':'0.1.0','title':'Christmas Edition','animations':result}, data
if __name__=='__main__':
    manifest,data=build()
    for key,value in dict(data,manifest=manifest).items():
        (ROOT/'content'/f'{key}.json').write_text(json.dumps(value,ensure_ascii=False,separators=(',',':'))+'\n')
