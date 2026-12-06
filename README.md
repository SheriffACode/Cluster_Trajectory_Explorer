# Cluster Trajectory Explorer

[Open the interactive trajectory explorer](https://sheriffacode.github.io/Cluster_Trajectory_Explorer/) to examine cluster paths across simulated conditions. The site runs from index.html.

## Run the Python companion

Install `dash plotly matplotlib numpy pandas` with pip. Run `python app2.py --demo` for a small synthetic example, or `python app2.py path/to/ClusterComposition_1.csv` with the study data. Open the local address Dash prints in the terminal.

The app matches clusters across time by overlap of member positions and distance between centroids. It reads simulation time, experiment parameters, replicate and cluster IDs, centroids and member coordinates. See the required column list in [app2.py](app2.py). The raw CSV stays outside Git. This is a standalone Dash application. It does not rebuild the static HTML page.
