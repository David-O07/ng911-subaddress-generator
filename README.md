# ng911-subaddress-generator
ArcGIS Python tool for automated NG9-1-1 subaddress generation  that reduces 45+ hour manual process to a streamlined and repeatable workflow.

## Overview
Emergency services require precise location data to save lives. Under NG9-1-1 standards, every apartment, suite, and unit needs a unique subaddress identifier—but manually creating 6,000+ records across 400 buildings meant weeks of repetitive, error-prone data entry.
This Python automation tool instantly generates and populates subaddress records, reducing a 45+ hour manual process to a streamlined, repeatable workflow.

## Features
- Automated bulk generation of NG9-1-1 compliant subaddress records
- Eliminates manual data entry errors
- Processes hundreds of buildings in minutes
- Easy-to-use ArcGIS toolbox interface
- Standardized formatting for emergency services compatibility
  
## Requirements
- ArcGIS Pro (tested on version 3.5.2)
- Address point feature class with fields:
- UNIT (text)
- WASTE_ID1 (text)
- FULLADDY (text)
- CIVICFULL (text)
- Floor (numeric)
- Write permissions to target feature classes
  
## Important: Select exactly one base address feature before running the tool

## Installation & Setup
- Download the .atbx and .py files from this repository
- Place both files in a shared network location accessible to all users
- In ArcGIS Pro, navigate to the Catalog pane
- Right-click "Toolboxes" → "Add Toolbox"
- Browse to your network location and select the .atbx file
  
## Usage
- Select a base address feature in your feature class (this will be duplicated)
- Open the toolbox in ArcGIS Pro
- Double-click the subaddress generation tool
- Set input parameters:
- Feature Class: Your address points layer
- Multi-floor building: Check if units span multiple floors
- Floor range: Start/end floors (if multi-floor)
- Units per floor: Number of units on each floor
- Unit numbering: Starting unit number and total count
- Label as Apartment: Adds the label "Apartment" vs just unit numbers
- Dry Run: Preview mode - shows what will be created without making changes
- Click "Run"
  
Pro tip: Always run in Dry Run mode first to preview results!

## File Structure
ng911-subaddress-generator/
├── subaddress_generator.atbx    # ArcGIS Pro toolbox
├── subaddress_script.py         # Python automation script
└── README.md                    # This file

## Impact
- Time Savings: 45+ hours → minutes
- Accuracy: Eliminates manual entry errors
- Scalability: Handles thousands of records automatically
- Compliance: Ensures NG9-1-1 standard adherence

## Contributing
If you're working with NG9-1-1 implementation and have suggestions or improvements, feel free to open an issue or submit a pull request.
David Oladejo
GIS Technician Summer Student, Dufferin County (2025)
