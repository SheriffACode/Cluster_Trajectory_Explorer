# Cluster Trajectory Explorer

[Open the interactive explorer](https://SheriffACode.github.io/Cluster_Trajectory_Explorer/) · [Dash source](implementation/app2.py) · [Input data](data/) · [Track export](results/)

**Which cluster at the next time point corresponds to the one I am following now?** The explorer traces how cluster centroids move while their membership changes. Choose a simulation setting and replicate before interpreting a path.

![Two synthetic cluster trajectories](results/tracks.png)

## How the matching works

The code first compares the overlap of member positions. It then considers nearby centroids for the remaining observations. An unmatched detection starts a new track. The default overlap threshold is 0.15 and the maximum distance is 10 lattice units. Ambiguous mergers or divisions need visual review. A matched trajectory is an estimate of continuity.

The [included example](data/demo_tracks.csv) has two synthetic clusters at eleven time points. The [output table](results/trajectories.csv) shows how the observed IDs relate to the inferred track IDs.

## Run it on GitHub

[Open Run project](https://github.com/SheriffACode/Cluster_Trajectory_Explorer/actions/workflows/run-project.yml) and select **Run workflow** on `main`. Open the completed run and download the results under **Artifacts**. The workflow runs the same matching function as the Dash application and exports its tracks. It has read-only access to the repository. If you are visiting the project, fork it and run the workflow from the Actions tab of your fork.

For a local run, use Python 3.11 in a fresh environment at the repository root.

```bash
python -m pip install -r requirements.txt
python run.py
```

[run.py](run.py) writes to `outputs/`. The [saved results](results/) remain available for comparison.

## Explore your own trajectories

Run `python implementation/app2.py --demo` and open the local address printed by Dash. For your own data use `python implementation/app2.py path/to/ClusterComposition_1.csv`. See the [column guide](data/) for the expected input. The existing [static explorer](index.html) continues to run independently of the Dash server.
