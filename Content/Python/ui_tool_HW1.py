import unreal

def get_unique_path(folder_path, asset_name):
    """
    Helper function to prevent overwriting existing assets.
    Checks if a file exists and appends a numeric suffix (e.g., _1, _2) until it finds a free name.
    """
    # Ensure folder path ends with a slash so the final string formats correctly
    if not folder_path.endswith('/'):
        folder_path += '/'
        
    path = folder_path + asset_name
    counter = 1
    
    # Keep looping and incrementing the counter as long as the current path is already taken
    while unreal.EditorAssetLibrary.does_asset_exist(path):
        path = folder_path + asset_name + "_" + str(counter)
        counter += 1
        
    return path


def create_cube_asset(folder_path="/Game/", asset_name="MyCube"):
    """
    Spawns a standard engine Cube in the specified folder with a guaranteed unique name.
    """
    
    destination_path = get_unique_path(folder_path, asset_name)
    
    # Duplicate the hidden engine base shape to our new destination
    new_asset = unreal.EditorAssetLibrary.duplicate_asset("/Engine/BasicShapes/Cube.Cube", destination_path)
    
    # Log the success or failure to the Unreal Output Log for the user
    if new_asset:
        unreal.log("DevToolHW1: Created cube at " + destination_path)
    else:
        unreal.log_error("DevToolHW1: Failed to create cube.")


def create_sphere_asset(folder_path="/Game/", asset_name="MySphere"):
    """
    Spawns a standard engine Sphere in the specified folder with a guaranteed unique name.
    """
    destination_path = get_unique_path(folder_path, asset_name)
    new_asset = unreal.EditorAssetLibrary.duplicate_asset("/Engine/BasicShapes/Sphere.Sphere", destination_path)
    
    if new_asset:
        unreal.log("DevToolHW1: Created sphere at " + destination_path)
    else:
        unreal.log_error("DevToolHW1: Failed to create sphere.")


def create_cylinder_asset(folder_path="/Game/", asset_name="MyCylinder"):
    """
    Spawns a standard engine Cylinder in the specified folder with a guaranteed unique name.
    """
    destination_path = get_unique_path(folder_path, asset_name)
    new_asset = unreal.EditorAssetLibrary.duplicate_asset("/Engine/BasicShapes/Cylinder.Cylinder", destination_path)
    
    if new_asset:
        unreal.log("DevToolHW1: Created cylinder at " + destination_path)
    else:
        unreal.log_error("DevToolHW1: Failed to create cylinder.")


def create_cone_asset(folder_path="/Game/", asset_name="MyCone"):
    """
    Spawns a standard engine Cone in the specified folder with a guaranteed unique name.
    """
    destination_path = get_unique_path(folder_path, asset_name)
    new_asset = unreal.EditorAssetLibrary.duplicate_asset("/Engine/BasicShapes/Cone.Cone", destination_path)
    
    if new_asset:
        unreal.log("DevToolHW1: Created cone at " + destination_path)
    else:
        unreal.log_error("DevToolHW1: Failed to create cone.")


def create_plane_asset(folder_path="/Game/", asset_name="MyPlane"):
    """
    Spawns a standard engine Plane in the specified folder with a guaranteed unique name.
    """
    destination_path = get_unique_path(folder_path, asset_name)
    new_asset = unreal.EditorAssetLibrary.duplicate_asset("/Engine/BasicShapes/Plane.Plane", destination_path)
    
    if new_asset:
        unreal.log("DevToolHW1: Created plane at " + destination_path)
    else:
        unreal.log_error("DevToolHW1: Failed to create plane.")


def open_wave_editor(asset_path="/Game/Wave/Wave"):
    """
    Finds the Wave asset and opens its special editor window.
    """
    # Try to load the asset from your project folders
    wave_asset = unreal.EditorAssetLibrary.load_asset(asset_path)
    
    if wave_asset:
        # Get the "Editor Subsystem" (the part of Unreal that handles windows)
        subsystem = unreal.get_editor_subsystem(unreal.AssetEditorSubsystem)
        
        # Tell Unreal to open the editor for this specific asset
        subsystem.open_editor_for_assets([wave_asset])
        unreal.log(f"DevToolHW1: Opened Wave Editor for {asset_path}")
    else:
        unreal.log_error(f"DevToolHW1: Wave asset not found at {asset_path}. Check your path!")

# This block allows the script to be run directly for testing purposes
if __name__ == "__main__":
    create_cube_asset()
    create_sphere_asset()
    create_cylinder_asset()
    create_cone_asset()
    create_plane_asset()
    open_wave_editor()