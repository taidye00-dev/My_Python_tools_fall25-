# My Python Plugins 

This is a collection of python plugins I build to help with 3D art pipeline 

* __Limb Rigger__ 
  
  rigging tool to automaticlly rig the arm/leg with given joints
  
* __Substance to Unreal__

  send mesh and textures from substance to unreal 
____________________
# tech stack 


|Name  |Version|
|-------|------|
|Python |3.11.9|
|Poetry |2.2.1 |
|PySide |6     |

_____

## Limb Rigger 

<img src="Documentation/Assets/Limb Rigging tools Capture.png" width=500>

### How to install:

1. copy ```src/LimbRigger.py``` to the ```Documents/maya/scripts/``` folder

2. Reload maya, on any shelf, click on the gear button, and click ```Edit shelf```, in the edit shelf window , add a new shelf button, name it limb rigger


<img src= "Documentation/Assets/install-Limb-rigger_01.png" width=500>

3. go to the command tab of the edit shelf window and ass the following python command:
```py
from LimbRigger import run
run()
```
<img src= "Documentation/Assets/install-Limb-rigger_02.png" width=500>

### How to use 

1. select the 3 joints you neeed to rig. 

2.  Use the slider to control the size of the controllers

3.  click on the ```Rig Limb``` button 
 

## Substance to unreal

## How to install 
Copy ```src/Subs_to_Unreal/modules``` and ```src/Subs_to_Unreal/plugins``` to the ```Documents/Adobe/Adobe Substance 3D Painter/Python``` folder.

restart Substance painter, and the plugin should appear under:
```File/send to Unreal engine```

*To allow imprting to Unreal Engine go to the project settings of your unreal porject cheak in ```Enable Remotr Excution``` under ```Plugins/Python```

<!-- put img of ue proj settings here -->

##3 How to use 

simply click on ```File/sned to Unreal Engine``` and the model & textures should be automaticlly sned tover to your oppening unreal engine project and the mayerial should be automaiclly built and assignged
