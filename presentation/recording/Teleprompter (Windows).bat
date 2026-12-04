@echo off
rem Opens the teleprompter as its own Edge window at the top of the screen, under the webcam.
start "" msedge --app="file:///%~dp0teleprompter.html" --window-position=0,0 --window-size=1600,700
