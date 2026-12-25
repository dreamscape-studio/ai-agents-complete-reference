# Worked example: animating a 3D mesh with code

A common problem: you have a ready licensed mesh (for example a dinosaur in GLB format) with no skeleton and no motion, and you need a usable walk cycle for a game or a showcase — with no paid tools and no restricted licences.

## The method (entirely original)
1. **Start from a commercially licensed asset** (CC0 or equivalent) and record its source and licence. A static mesh with its textures is enough.
2. **Understand the axes and bounds:** read the mesh vertices and bounds; determine the length, height, and width directions, and where the legs, tail, and head sit as coordinate ranges.
3. **Define the deformation procedurally:** for each frame of the walk cycle, move the leg vertices by rotating around the hip point at opposite-phase angles between the two sides, with a foot lift during swing, a slight body bob, tail sway, and gentle head motion. Constrain the leg region to a coordinate range so the tail and arms do not distort.
4. **Bake the motion into the file:** store each frame as a morph target with displacement deltas from the original pose, and add a weights animation channel that moves between the targets. The original textures and structure stay as they are.
5. **Verify:** open the resulting file, count the targets, animations, and textures, and view rendered frames before relying on it.

## Measured result in our experiment
A mesh of roughly 16 thousand vertices, 24 morph targets for one walk cycle, one animation, original textures preserved, one file that opens in GLB viewers and common 3D programs.

## The most important lesson: licensing
There are AI models that transfer motion from video to a mesh automatically and at astonishing speed — but many carry a noncommercial research licence that covers the outputs themselves, so they cannot ship in a product that sells. The procedural code method is slower to set up for each motion, but it is legally clean end to end: a licensed asset plus your own code. Study motion from any reference, and implement it with your code in the published version.
