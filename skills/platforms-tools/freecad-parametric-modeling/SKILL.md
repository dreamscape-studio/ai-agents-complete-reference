---
name: freecad-parametric-modeling
description: "Use when: 3D or drafting work in FreeCAD Parametric Modeling is needed, involving PartDesign bodies, sketches, spreadsheets, and TechDraw pages."
license: MIT
---

# FreeCAD Parametric Modeling

Category: platforms-tools

## When to use

3D or drafting work in FreeCAD Parametric Modeling is needed, involving PartDesign bodies, sketches, spreadsheets, and TechDraw pages.

## Inputs

Reference drawings or measurements, units and tolerances, target output (print, render, manufacture), and file format.

## Steps

1. Set units, grid, and project origin before modeling; fixing scale later corrupts assemblies and exports.
2. Build parametrically with PartDesign bodies, sketches, spreadsheets, and TechDraw pages so dimensions can change without remodeling from scratch.
3. Name parts, layers, and components systematically and keep a clean hierarchy or feature tree.
4. Check interference, clearances, and mass or volume where the design must physically fit or print.
5. Export in the required format and reopen the export to verify scale, orientation, and completeness.
6. Version the source file with dated milestones so a bad edit never destroys the only copy.

## Outputs

A parametric, correctly scaled model with verified exports and versioned source files.

## Limits and pitfalls

Pretty renders hide broken geometry: validate watertightness for printing, tolerances for manufacture, and never trust an export you have not reopened.
