from pathlib import Path
import os
import substance_painter
from PySide6.QtGui import QAction
import shutil
import remote_execution
import threading



def sendToUnrealEngine():

    filepath = Path(substance_painter.project.file_path())

    exportDir = str(filepath.parent / substance_painter.project.name())
   

    if os.path.exsist(exportDir):
        shutil.rmtree(exportDir)

    os.makedirs(exportDir, exist_ok=True)
    print(f"exporting to {exportDir}")

    textureSets = substance_painter.textureset.all_texture_sets()
    exportList = []
    for textureSet in textureSets:
        exportList.append({"rootPath": str (textureSet)})

        print(exportList)
        exportPresset = substance_painter.resource.ResourceID (
        context="starter_assests",
        name = "Unreal Engine (Packed)"
        )

        exportConfig = {
            "exportShaderParams" : False,
            "exportpath" : exportDir,
            "defaultExportPreset" : exportPresset.url(),
            "exportList" : exportList,
            "exportParamaters" :
            [
                {
                    "paramaters":
                    {
                        "fileFormat": "tga",
                        "bitDepth" : "8",
                        "dithering" : True,
                        "paddingAlgorithm" : "infanite"
                    }    
                }
            ]
        }
        substance_painter.export.export_project_textures(exportConfig)

        meshNames = substance_painter.project.name() + ".fbx"
        meshExportPath = str(Path(exportDir) / meshNames)
        substance_painter.export.export_mesh(meshExportPath, substance_painter.export.MeshExportOption.BaseMesh)

        pluginDir = Path(__file__).parent.parent
        libPath = str(pluginDir / "modules" / "UnrealUtilities.py")\
        
        with open(libPath, "r") as libFile :
            lines = libFile.readlines()

        exportDir = exportDir.replace("\\","/") 
        lines.append(f"\nUnrealUtilites().ImportFromDir('{exportDir}')")
        command = "".join(lines)
        print(command)

    thread = threading.Thread(target=sendToUnrealEngine, args=(command,))
    thread.start()

def SendCommandToUnrealEngine(command):
    try:
        remoteExc = remote_execution.RemoteExecution()
        remoteExc.start()
        remoteExc.open_command_connection(remoteExc.remote_nodes)
        remoteExc.run_command(command)
        remoteExc.stop()
    
    except Exception as e:
        print("Error when sending command to unreal: {e}")
        





def start_plugin():
    print("start substance to ue")
    sendToUnrealAction = QAction("send to unreal engine", triggered = sendToUnrealEngine)
    substance_painter.ui.add_action(substance_painter.ui.ApplicationMenu.File, sendToUnrealAction)
    substance_painter.ui.sendToUnrealAction = sendToUnrealAction

def close_plugin():
    print("closing subatcne to ue")