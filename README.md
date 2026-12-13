Setting up the environment for the tool:

This tool was written to run on Linux, but in theory should work on any python platform. If you have a problem, go ahead and open an issue. There is no GUI, it is command line only.

Install python 3 on your system.

Clone this repo, then run these commands in the repo folder:
```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e .
```


This tool works in two steps, downloading the product information from rifftrax.com and caching it on your computer, and then scanning your rifftrax files and renaming them and adding images and metadata to work with Kodi/Jellyfin (and anything else that is compatible with kodi nfo files).

To download the rifftrax data, run riffscrape. The data and images are stored in the .riffmanage folder inside your home folder.

Then run riffsort in the folder containing your rifftrax videos. The videos must all be in the root folder, subfolders will be ignored. Identified videos will be sorted into subfolders, and the needed nfo and image files will be placed in the folder. 

vtt subtitles will also be scanned and identified in a separate scan step. 

NOTES:
iRiff data isn't currently available from the rifftrax site, so don't try to sort them.
