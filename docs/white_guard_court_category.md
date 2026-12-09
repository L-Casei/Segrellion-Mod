# White Guard court positions

The five positions use priority 10000 to 9996, commander first. This works independently of the optional GUI override and does not change any native AGOT position.

The category patch is deliberately generated from the installed AGOT GUI, not from vanilla CK3, to preserve the Kingsguard and other AGOT interface changes. From the mod root:

```powershell
python tools/patch_white_guard_court_gui.py "C:\Program Files (x86)\Steam\steamapps\workshop\content\1158310\2962333032" --check
python tools/patch_white_guard_court_gui.py "C:\Program Files (x86)\Steam\steamapps\workshop\content\1158310\2962333032"
```

Adjust the path to your actual AGOT installation. Alternatively supply the exact original AGOT gui/window_court_positions.gui. The generator inserts a separate heading and filtered native cards before the ordinary positions, only for the current ruler of the White Guard. It leaves the original grid intact for other rulers, and preserves the denied-position section. It never writes to the AGOT installation. The generator expects the CK3 1.19 court/council model and refuses to patch an unfamiliar layout. Review the generated file, test in game and commit it if compatible. The generated GUI is not currently included because the matching AGOT source was not available. No game test has been performed.
