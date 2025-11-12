from unreal import (AssetToolsHelpers,
                    AssetImportTask,
                    FbxImportUI,
                    StaticMesh,
                    Texture2D,
                    EditorAssetLibrary,
                    StaticMaterial,
                    StringLibrary,
                    Material,
                    MaterialEditingLibrary,
                    MaterialExpressionTextureSampleParameter2D as TextureSample2D,
                    MaterialProperty,
                    MaterialFactoryNew,
                    MaterialInstanceConstant,
                    MaterialInstanceConstantFactoryNew,
                    TextureParameterValue,
                    MaterialParameterInfo,

                    )
from pathlib import Path
print("hello from vs")
class UnrealUtilites:
    def __init__(self):
         self.substanceRootDir = "/game/substance/"
         self.substanceTempDir = self.substanceRootDir + "Temp"

         self.baseColorName = "BaseColor"
         self.normalName = "Normal" 
         self. occRoughnessMetallicName = "OcclusionRoughnessMetallic"

         self.baseMaterialName = "M_SubtanceBAse"

         self.baseMaterialPath = self.substanceRootDir + self.baseMaterialName


    def LoadMeshFromPath(self,meshPath):
        meshName = Path(meshPath).stem
        print(f"mesh Name is: {meshName}")
        importTask = AssetImportTask()
        importTask.replace_existing = True
        importTask.filename = str(meshPath)  #file importing
        importTask.destination_path = "/Game/" + meshName #wherre to put the file
        importTask.automated = True
        importTask.save = True

        fbxImportOptions = FbxImportUI()
        fbxImportOptions.import_mesh = True
        fbxImportOptions.import_as_skeletal = False
        fbxImportOptions.import_materials = False
        fbxImportOptions.static_mesh_import_data.combine_meshes = True

        importTask.options = fbxImportOptions


        AssetToolsHelpers.get_asset_tools().import_asset_tasks([importTask])
        imported = importTask.get_objects()[0]
        print(imported)
        return imported
    
    def LoadTextureFromPath(self, texturePath):
        importTask = AssetImportTask()
        importTask.replace_existing = True
        importTask.filename = str(texturePath)
        importTask.destination_path = self.substanceTempDir
        importTask.automated = True
        importTask.save = True 

        AssetToolsHelpers.get_asset_tools().import_asset_tasks([importTask])
        imported = importTask.get_objects()[0]
        print(imported)
        return imported


    def ImportFromDir(self, dir):
        meshes = []
        textures = []

        for path in Path(dir).iterdir():
            if ".fbx" in str(path).lower():
                meshes.append(self.LoadMeshFromPath(path))
            else:
                textures.append(self.LoadTextureFromPath(path))

        for mesh in meshes:
            self.BuildMaterialForMesh(mesh, textures)
        

    def BuildMaterialForMesh (self, mesh: StaticMesh, textures: list[Texture2D]):
        meshName = mesh.get_name()
        materialDir = f"/Game/{meshName}/Materials/"
        EditorAssetLibrary.delete_directory(materialDir)
        for i, MaterialElement in enumerate(mesh.static_materials):
            MaterialElement: StaticMaterial = MaterialElement
            print(f"found Material: {MaterialElement.material_slot_name} at index: {i}")
            basecolor, normal, occRoughnessMetallic = self.GetTexturesForMaterial(mesh.get_name(), MaterialElement, textures)

            print(f"textures are:")
            print(basecolor)
            print(normal)
            print(occRoughnessMetallic)
            basemat = self.BuildBaseMaterial()
            print(f"made base material:{basemat}")

            MaterialName = StringLibrary.conv_name_to_string(MaterialElement.material_slot_name)
            MaterialIntName = "MInt_"
            MaterialInst: MaterialInstanceConstant = AssetToolsHelpers.get_asset_tools().create_asset(
                asset_name = MaterialIntName,
                package_path = materialDir + MaterialName,
                asset_class = MaterialInstanceConstant,
                factory = MaterialInstanceConstantFactoryNew()
            )

            MaterialInst.set_editor_property("parent", basemat)
            basecolorTextureParam = TextureParameterValue(MaterialParameterInfo(self.basecolorName), basecolor)
            normalTextureParam = TextureParameterValue(MaterialParameterInfo(self.normalName), normal)
            occRoughnessMetallicTextureParam = TextureParameterValue(MaterialParameterInfo(self.occRoughnessMetallicName), occRoughnessMetallic)
            MaterialInst.set_editor_property("texture_paramater_values",[basecolorTextureParam, normalTextureParam, occRoughnessMetallicTextureParam])

            mesh.set_material(i, MaterialInst)

            EditorAssetLibrary.rename_asset(basecolor.get_path_name(), f"{materialDir}/{MaterialName}{basecolor.get_name()}")
            EditorAssetLibrary.rename_asset(normal.get_path_name(), f"{materialDir}/{MaterialName}{normal.get_name()}")
            EditorAssetLibrary.rename_asset(occRoughnessMetallic.get_path_name(), f"{materialDir}/{MaterialName}{occRoughnessMetallic.get_name()}")

            EditorAssetLibrary.save_asset(MaterialInst.get_path_name())
            
        EditorAssetLibrary.save_asset(mesh.get_path_name())


    def GetTexturesForMaterial(self,meshName: str, materialElement: StaticMaterial, textures: list [Texture2D]):
        materialElement: StaticMaterial = materialElement
        materialSlotNameStr = StringLibrary.conv_name_to_string(materialElement.material_slot_name)


        basecolor = None
        normal = None
        occRoughnessMetallic = None

        for texture in textures:
            if meshName not in texture.get_name():
                continue

            if materialSlotNameStr not in texture.get_name():
                continue

            if self.baseColorName in texture.get_name():
                basecolor = texture
            if self.normalName in texture.get_name():
                normal = texture
            if self.occRoughnessMetallicName in texture.get_name():
                occRoughnessMetallic = texture

        return basecolor, normal, occRoughnessMetallic
    
    def BuildBaseMaterial(self):
        #make material with name self.basematname, at self.subrootdor, then using matfactnew() as the maker (which creates a new mat)
        if EditorAssetLibrary.does_asset_exist(self.baseMaterialPath):
            return EditorAssetLibrary.load_asset(self.baseMaterialPath)

        baseMat = AssetToolsHelpers.get_asset_tools().create_asset(
            asset_name = self.baseMaterialName,
            package_path = self.substanceRootDir,
            asset_class = Material,
            factory=MaterialFactoryNew()
        )
    
        baseColor = MaterialEditingLibrary.create_material_expression(baseMat, TextureSample2D, -800,0)
        baseColor.set_editor_property("parameter_name", self.baseColorName)
        MaterialEditingLibrary.connect_material_property(baseColor, "RGB", MaterialProperty.MP_BASE_COLOR)

        normal = MaterialEditingLibrary.create_material_expression(baseMat, TextureSample2D, -800,400)
        normal.set_editor_property("parameter_name", self.normalName)
        normal.set_editor_property("texture", EditorAssetLibrary.load_asset("/Engine/EngineMaterials/DefaultNormal"))
        MaterialEditingLibrary.connect_material_property(normal, "RGB", MaterialProperty.MP_NORMAL)
        
        occRoughnessMetallic = MaterialEditingLibrary.create_material_expression(baseMat, TextureSample2D, -800,600)
        occRoughnessMetallic.set_editor_property("parameter_name", self.occRoughnessMetallicName)
        MaterialEditingLibrary.connect_material_property(occRoughnessMetallic, "R", MaterialProperty.MP_AMBIENT_OCCLUSION)
        MaterialEditingLibrary.connect_material_property(occRoughnessMetallic, "G", MaterialProperty.MP_ROUGHNESS)
        MaterialEditingLibrary.connect_material_property(occRoughnessMetallic, "B", MaterialProperty.MP_METALLIC)
 


        EditorAssetLibrary.save_asset(baseMat.get_path_name())
        return baseMat


# UnrealUtilites().ImportFromDir("D:/ProfileRedirect/tlaws/Desktop/Tiffa/Test_Assets")
