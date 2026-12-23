"""Load the add-on's pure-Python .mesh reader/writer without its Blender layer."""
import sys, types, importlib.util, logging
R='D:/Documents_D/ck3-3d-tools/io_pdx_mesh/io_pdx_mesh/'
pk=types.ModuleType('pdxpk'); pk.__path__=[R]; pk.IO_PDX_LOG=logging.getLogger('pdx'); sys.modules['pdxpk']=pk
sp=importlib.util.spec_from_file_location('pdxpk.pdx_data',R+'pdx_data.py'); pdx=importlib.util.module_from_spec(sp); sys.modules['pdxpk.pdx_data']=pdx; sp.loader.exec_module(pdx)
read=pdx.read_meshfile; write=pdx.write_meshfile
GM="E:/Program Files (x86)/Steam/steamapps/common/Crusader Kings III/game/gfx/models/portraits/"
