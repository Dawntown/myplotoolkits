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
