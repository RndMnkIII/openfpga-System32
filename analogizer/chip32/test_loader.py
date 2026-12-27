# SPDX-License-Identifier: GPL-3.0-or-later
# Minimal interpreter for the Chip32 opcodes used by loader.asm (encodings from chip32.vm.arch). Not the real VM.
#   test_loader.py <loader.bin> <dir with the Game .json files>
import glob, struct, sys
code = open(sys.argv[1],'rb').read()
def run(files, start=2):
    m = bytearray(8192); m[:len(code)] = code
    r=[0]*16; pc=start; z=c=0; stack=[]; log=''; core=None; loads=[]; fh=None; pos=0; host=[]
    w=lambda a:m[a]|m[a+1]<<8
    for step in range(200000):
        op=w(pc); pc+=2; hi=op>>8; a=(op>>4)&15; b=op&15
        if op>=0x6000:
            nib=op>>12; addr=(op&0x0fff)<<1
            cond={6:True,7:not z,8:z,9:not c,10:c,11:True,12:not z,13:z,14:not c,15:c}[nib]
            if cond:
                if nib>=11: stack.append(pc)
                pc=addr
        elif 0x08<=hi<=0x0f or 0x18<=hi<=0x1f:
            reg=b
            if hi<0x10: imm=w(pc); pc+=2
            else: imm=w(pc)|w(pc+2)<<16; pc+=4
            f=hi&7
            v=[imm, r[reg]&imm, r[reg]|imm, r[reg]^imm, r[reg]+imm, r[reg]-imm, r[reg]-imm, r[reg]&imm][f]
            c=int(v<0 or v>0xffffffff); v&=0xffffffff; z=int(v==0)
            if f<6: r[reg]=v
        elif 0x28<=hi<=0x2f:
            d,s=b,a; f=hi&7
            v=[r[s], r[d]&r[s], r[d]|r[s], r[d]^r[s], r[d]+r[s], r[d]-r[s], r[d]-r[s], r[d]&r[s]][f]
            c=int(v<0 or v>0xffffffff); v&=0xffffffff; z=int(v==0)
            if f<6: r[d]=v
        elif hi==0x25: r[b]>>=a+1; z=int(r[b]==0)
        elif hi==0x32: r[b]=m[r[a]]; z=int(r[b]==0)
        elif hi==0x06:
            ad=w(pc); pc+=2; r[b]=struct.unpack_from('<I',m,ad)[0]
        elif hi==0x40:
            p=r[b]; e=m.index(0,p); log+=m[p:e].decode()
        elif hi==0x41: log+='%02x'%(r[b]&255)
        elif hi==0x42:
            if b==0 and a==0: pc=stack.pop()
        elif hi==0x46: return dict(exit=b,log=log,core=core,loads=loads,host=host)
        elif hi==0x53:
            s=r[b]; z=int(s in files)
            assert fh is None; loads.append(s) if z else None
        elif hi==0x56:
            d,s=b,a; z=int(r[d] in files)
            if z: assert fh is None; fh=files[r[d]]; pos=0; r[s]=len(fh)
        elif hi==0x57: fh=None
        elif hi==0x59:
            d,s=b,a; n=r[s]; z=int(pos+n<=len(fh))
            if z: m[r[d]:r[d]+n]=fh[pos:pos+n]; pos+=n
        elif hi==0x5b: core=r[b]
        elif hi==0x5c: host.append(r[b])
        elif hi==0x5d: z=int(r[b] in files)
        else: raise Exception('op %04x at %x'%(op,pc-2))
    raise Exception('loop')
import json
d=sys.argv[2]
n=0; summary={}
for f in sorted(glob.glob(d+'/*.json')):
    j=open(f,'rb').read(); inst=json.loads(j)['instance']; prof=inst['core_select']['id']
    ids={s['id'] for s in inst['data_slots']}
    for variant in (j, j.replace(b'\n',b'\r\n'), json.dumps(json.loads(j),separators=(',',':')).encode()):
        for snac in (None,0,0x10,0x11,0x15,0x17):
            files={0:variant}; 
            for i in ids: files[i]=b'x'
            if snac is not None: files[20]=struct.pack('<I',snac|(5<<6)|(2<<10))
            res=run(files); n+=1
            exp=6 if (prof==0 and snac==0x15) else prof
            assert res['exit']==0 and res['core']==exp and res['host']==[0x4002],(f,snac,res)
            want=[x for x in (1,2,3,4,6,7,20) if x in files]
            assert res['loads']==want,(res['loads'],want)
            summary[(prof,snac)]=res['core']
assert n, 'no Game files found'
print('OK', n, 'runs')
