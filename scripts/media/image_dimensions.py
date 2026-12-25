#!/usr/bin/env python3
# image_dimensions.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 image_dimensions.py IMAGE.png|IMAGE.jpg
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, struct, sys
def png_size(data):
    if data[:8]==b"\x89PNG\r\n\x1a\n" and len(data)>=24:
        return struct.unpack(">II",data[16:24])
def jpeg_size(data):
    if data[:2]!=b"\xff\xd8": return None
    i=2
    while i+9<len(data):
        if data[i]!=0xFF: i+=1; continue
        marker=data[i+1]; length=struct.unpack(">H",data[i+2:i+4])[0]
        if marker in (0xC0,0xC1,0xC2):
            h,w=struct.unpack(">HH",data[i+5:i+9]); return (w,h)
        i+=2+length
    return None
def main():
    p=argparse.ArgumentParser(description="Print PNG/JPEG pixel size without third-party libraries.")
    p.add_argument("files",nargs="+"); a=p.parse_args()
    for path in a.files:
        data=open(path,"rb").read(); size=png_size(data) or jpeg_size(data)
        print(f"{path}\t{size[0]}x{size[1]}" if size else f"{path}\tunknown format")
if __name__=="__main__": main()
