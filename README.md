Icons provided by the tango project, at https://commons.wikimedia.org/wiki/Tango_icons
Licensed under CC


Setting up the environment for the tool:

Install python 3 on your system.

Run these commands in the project folder:
python3 -m venv .venv
source .venv/bin/activate.fish
python -m pip install --upgrade pip
pip install -e .

Then run riffscrape to download data from rifftrax site. The data and images are stored in the .riffmanage folder inside your home folder.

Then run riffsort in the folder containing your rifftrax videos. The videos must all be in the root folder, subfolders will be ignored. Identified videos will be sorted into subfolders, and the needed nfo and image files will be placed in the folder. vtt subtitles will also be scanned and identified in a seperate scan step. 