import sys
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def main(out):
    original=sys.argv
    try:
        sys.argv=["app2.py","data/demo_tracks.csv"]
        import app2
    finally:
        sys.argv=original
    tracks=app2.build_tracks_df(app2.df,1,30,.9,1)
    assert len(tracks)==22 and tracks.TrackID.nunique()==2
    tracks.to_csv(out/"trajectories.csv",index=False)
    fig,ax=plt.subplots(figsize=(8,4))
    for key,t in tracks.groupby("TrackID"):
        t=t.sort_values("MCS")
        ax.plot(t.centroid_x_fix,t.centroid_y_fix,"o-",label=f"Track {key}")
    ax.set(title="Two synthetic trajectories across 11 observations",xlabel="Centroid x",ylabel="Centroid y")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(out/"tracks.png",dpi=130)
    plt.close(fig)
