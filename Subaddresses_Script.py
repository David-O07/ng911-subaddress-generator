import arcpy
# Set workspace explicitly (this is the SDE path you provided)
#arcpy.env.workspace = r"Z:\D22 Digital Mapping\STUDENTS_EC\2025\Subaddresses_Student_2025\Debug.gdb"

# Get parameters from the tool
fc = arcpy.GetParameterAsText(0)
use_multifloor = arcpy.GetParameter(1)
start_floor = arcpy.GetParameter(2)
end_floor = arcpy.GetParameter(3)
units_per_floor = arcpy.GetParameter(4)
start_unit = arcpy.GetParameter(5)
num_units = arcpy.GetParameter(6)
label_as_apartment = arcpy.GetParameter(7)
dry_run = arcpy.GetParameter(8)

# Get all fields (except OID and Shape)
desc = arcpy.Describe(fc)
oid_field = desc.OIDFieldName
shape_field = desc.ShapeFieldName

fields = [f.name for f in arcpy.ListFields(fc)
          if f.name not in (oid_field, shape_field, shape_field + "@")]

fields_with_shape = ["SHAPE@"] + fields

# Get one selected address point to duplicate
with arcpy.da.SearchCursor(fc, fields_with_shape) as search_cursor:
    base_row = None
    for row in search_cursor:
        base_row = row
        break

if base_row is None:
    arcpy.AddError("No feature selected. Select one base address.")
    raise SystemExit()

# Generate UNIT numbers
unit_numbers = []
if use_multifloor:
    for floor in range(start_floor, end_floor + 1):
        for room in range(1, units_per_floor + 1):
            unit_numbers.append(floor * 100 + room)
else:
    for i in range(num_units):
        unit_numbers.append(start_unit + i)

if unit_numbers: #Temp solution to avoid duplicating the original row
    unit_numbers = unit_numbers[1:]

if len(unit_numbers) < 1:
    arcpy.AddError("No units generated. Check input settings.")
    raise SystemExit()

# Preview Option
if dry_run:
    arcpy.AddMessage("🧪 Dry run mode enabled. No features will be duplicated or edited.")
    arcpy.AddMessage(f"Would duplicate {len(unit_numbers)} rows.")
    for i in unit_numbers:
        label = f"Apartment {i}" if label_as_apartment else str(i)
        arcpy.AddMessage(f" - Would create subaddress: {label}")
    raise SystemExit()

# -- BEGIN EDIT SESSION --
edit = arcpy.da.Editor(desc.path)
edit.startEditing(False, False)
edit.startOperation()

# Duplicate the feature X times
inserted_oids = []
with arcpy.da.InsertCursor(fc, fields_with_shape) as insert_cursor:
    for _ in range(len(unit_numbers)):
        oid = insert_cursor.insertRow(base_row)
        inserted_oids.append(oid)

# Select the new rows
oid_list_str = ','.join(map(str, inserted_oids))
where_clause = f"{oid_field} IN ({oid_list_str})"
arcpy.management.SelectLayerByAttribute(fc, "NEW_SELECTION", where_clause)

# Get base values for update
fields_to_update = ["UNIT", "WASTE_ID1", "FULLADDY", "CIVICFULL", "Floor"]
unit_text = "APARTMENT" if label_as_apartment else "UNIT"
with arcpy.da.SearchCursor(fc, fields_to_update) as search_cursor:
    for base_row in search_cursor:
        base_wasteid = base_row[1].rsplit('-', 1)[0]
        base_address = base_row[2].rsplit(unit_text, 1)[0].strip()
        base_wc = base_row[3].split('-')[0]
        break
    else:
        arcpy.AddError("No rows selected for update.")
        raise SystemExit()

# Update duplicated rows
with arcpy.da.UpdateCursor(fc, fields_to_update) as update_cursor:
    for i, row in zip(unit_numbers, update_cursor):
        row[0] = f"Apartment {i}" if label_as_apartment else str(i)
        row[1] = f"{base_wasteid}-{i}"
        row[2] = f"{base_address} {unit_text} {i}"
        row[3] = f"{base_wc}-{i}"
        row[4] = i//100 if label_as_apartment else None
        update_cursor.updateRow(row)

# -- END EDIT SESSION --
edit.stopOperation()
edit.stopEditing(True)

arcpy.AddMessage("Subaddress duplication and update complete.")
