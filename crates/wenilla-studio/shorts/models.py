# models.py <part of a model path>: CreatureDisplayInfo rows that use such a model
import struct,sys; sys.path.insert(0,'.'); import props
dbc=props.raw
M,ms=dbc('CreatureModelData'); D,ds=dbc('CreatureDisplayInfo')
mod={r[0]:ms(r[2]) for r in M}
for r in D:
    p=mod.get(r[1],'')
    if sys.argv[1].lower() in p.lower(): print(r[0],p,'extra',r[3],struct.unpack('<f',struct.pack('<I',r[4]))[0],[ds(x) for x in r[6:9] if x>0])
