
# Take result of YOLO
import os
import pandas as pd

class Result:
    def __init__(self, cid, name, lx, ly, rx, ry, conf):
        self.cid = cid
        self.name = name
        self.lx = lx
        self.ly = ly
        self.rx = rx
        self.ry = ry
        self.conf = conf


def take_outcome()->list[Result]:
    dirs = [d for d in os.listdir("runs/detect") if os.path.isdir(os.path.join("runs/detect", d))]
    latest_dir = max(dirs, key=lambda d: os.path.getmtime(os.path.join("runs/detect", d)))

    dir_path = os.path.join("runs/detect", latest_dir, "labels")
    files = os.listdir(dir_path)

    results = []
    if files:
        text_file_name = files[0]
        text_path = dir_path + "/" + text_file_name

        
        id_name = pd.read_csv("id_name.csv")

        with open(text_path) as f:
            for line in f:
                line = line.strip()

                if not line:
                    continue
                print(line)

                cid, lx, ly, rx, ry , conf= line.split()

                # Take name from cid.
                name = id_name.loc[id_name["クラスID"] == int(cid)]["日本語名"].iloc[0]

                res = Result(
                    int(cid),
                    str(name),
                    float(lx),
                    float(ly),
                    float(rx),
                    float(ry),
                    float(conf)
                )
                
                results.append(res)
    return results
