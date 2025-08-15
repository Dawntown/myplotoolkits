# myplotoolkits
record some useful commands for scientific plotting

## env installation

According to [Python-graph-gallery](https://python-graph-gallery.com/) and [R-graph-gallery](https://r-graph-gallery.com/), the following packages are needed:

```
micromamba create -n pl -f environment.yml
micromamba activate pl

# some of the packages are not available in conda-forge or pip,
# so we need to install them manually

R -e "devtools::install_github('davidsjoberg/ggsankey')"
R -e "install.packages('ggstream')"
sudo snap install drawio # or brew install drawio
```

## package installation

```
git clone https://github.com/Dawntown/myplotoolkits.git
cd myplotoolkits
pip install -e .
```

**Updates**:
- 2025-08-15: add China traditional color palette according to [China Color R package](https://github.com/zhiming-chen/chinacolor)
- 2025-08-15: add `combine_plots` function to combine multiple plots into a single figure
- 2025-08-15: add `styles.set` function to set the style of the plots for presentation and post-editing

