# DAB Converter for Solid-State Transformer Applications (PLECS Virtual Prototype)
Tool: PLECS Standalone vX.X (Octave initialization). No MATLAB required.
Python 3.13 (figures: analysis/requirements.txt).
## Structure
- plecs/ models + parameter scripts (dab_params.m is the single source of truth)
- docs/ design decisions, anomaly log, figure register
- results/ simulation exports; report/ figures and manuscript
## Reproduce
Open any model in plecs/. Its initialization runs dab_params.m and dab_derived.m automatically.