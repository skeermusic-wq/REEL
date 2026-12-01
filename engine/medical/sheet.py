import os
import sys,glob
from PIL import Image
fs=sorted(glob.glob('t_*.jpg'));
w,h=270,480;cols=6;rows=(len(fs)+cols-1)//cols
im=Image.new('RGB',(w*cols,h*rows))
for i,f in enumerate(fs): im.paste(Image.open(f).resize((w,h)),((i%cols)*w,(i//cols)*h))
im.save('sheet.jpg',quality=85);print(len(fs))
