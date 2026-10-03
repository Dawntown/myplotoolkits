"""Deterministic gallery inputs. Generated files are disposable."""
from pathlib import Path
import argparse
import json
import numpy as np
import pandas as pd

TABLES = {
    'brain_connectivity.csv': """source,target,weight
L-Frontal,L-Parietal,0.82
L-Frontal,L-Temporal,0.55
L-Frontal,R-Frontal,0.68
L-Parietal,L-Occipital,0.48
L-Temporal,R-Temporal,0.72
R-Frontal,R-Parietal,0.77
R-Frontal,R-Temporal,0.46
R-Parietal,R-Occipital,0.63
R-Temporal,R-Occipital,0.52
""",
    'cell_cycle_angles.csv': """cell_id,phase,angle
C01,G1,0.08
C02,G1,0.22
C03,G1,0.38
C04,G1,0.51
C05,G1,0.67
C06,G1,0.81
C07,G1,0.96
C08,G1,1.12
C09,G1,1.29
C10,G1,1.43
C11,S,1.63
C12,S,1.77
C13,S,1.94
C14,S,2.08
C15,S,2.21
C16,S,2.36
C17,S,2.49
C18,S,2.63
C19,S,2.78
C20,S,2.96
C21,G2,3.20
C22,G2,3.34
C23,G2,3.48
C24,G2,3.62
C25,G2,3.77
C26,G2,3.91
C27,G2,4.06
C28,G2,4.22
C29,G2,4.39
C30,G2,4.57
C31,M,4.82
C32,M,4.98
C33,M,5.16
C34,M,5.31
C35,M,5.48
C36,M,5.63
C37,M,5.79
C38,M,5.94
C39,M,6.08
C40,M,6.22
""",
    'cell_cycle_distribution.csv': """cell_type,G1,S,G2M
T cells,620,210,170
B cells,700,160,140
Myeloid cells,550,250,200
Tumor cells,400,320,280
""",
    'fictional_flow_routes.csv': """source,target
R1,R5
R5,R9
R7,R3
""",
    'fictional_vector_field.csv': """region,u,v
R1,0.4,0.1
R2,0.2,0.4
R3,-0.3,0.2
R4,0.1,-0.3
R5,0.5,0.1
R6,-0.2,0.4
R7,-0.4,0.2
R8,0.3,-0.2
R9,0.2,-0.4
""",
    'reference_arc_edges.csv': """source,target
0,3
0,5
1,4
2,6
3,5
""",
    'reference_arc_nodes.csv': """node,label
0,A
1,B
2,C
3,D
4,E
5,F
6,G
""",
    'reference_chernoff.csv': """label,smile,eye,brow,width
Sample A,0.25,0.35,0.25,0.25
Sample B,0.75,0.70,0.75,0.70
Sample C,0.45,0.80,0.35,0.55
Sample D,0.80,0.30,0.60,0.35
""",
    'reference_circle_packing.csv': """path,value
Study/Group A/Sample 1,35
Study/Group A/Sample 2,25
Study/Group B/Sample 3,15
Study/Group B/Sample 4,25
""",
    'reference_delivery_span.csv': """method,lower,median,upper
同城快递,1,2,3
标准快递,2,4,6
经济配送,4,7,11
""",
    'reference_hierarchy.csv': """node,parent
0,
1,0
2,0
3,1
4,1
5,2
6,2
7,3
8,3
9,4
10,4
11,5
12,5
13,6
14,6
""",
    'reference_hierarchy_values.csv': """label,parent,value
All,,100
X,All,55
Y,All,45
X1,X,20
X2,X,35
Y1,Y,15
Y2,Y,30
""",
    'reference_hive_edges.csv': """source,target
0,3
0,4
1,5
2,4
3,6
4,7
5,8
1,7
""",
    'reference_hive_nodes.csv': """node,role,order
0,Source,1
1,Source,2
2,Source,3
3,Relay,1
4,Relay,2
5,Relay,3
6,Sink,1
7,Sink,2
8,Sink,3
""",
    'reference_isotype.csv': """category,value
Category A,8
Category B,5
Category C,3
""",
    'reference_kpi.csv': """name,actual,target
准时交付率,83,90
一次通过率,97,95
客户留存率,79,85
""",
    'reference_marimekko.csv': """region,brand,sales
东部,A,40
东部,B,20
东部,C,10
西部,A,15
西部,B,25
西部,C,10
南部,A,12
南部,B,8
南部,C,10
""",
    'reference_network_edges.csv': """source,target
0,3
0,4
1,3
1,5
2,4
2,5
3,6
4,7
5,8
4,8
""",
    'reference_network_nodes.csv': """node,group
0,red
1,red
2,red
3,blue
4,blue
5,blue
6,green
7,green
8,green
""",
    'reference_process_comparison.csv': """step,before,after
受理,18,14
审核,31,24
处理,42,29
复核,26,22
反馈,20,12
""",
    'reference_radial.csv': """channel,completion,hour,orders
网站,86,00–04,18
门店,64,04–08,31
合作方,78,08–12,74
社交媒体,92,12–16,63
邮件,55,16–20,88
活动,71,20–24,47
""",
    'reference_rank_values.csv': """period,A,B,C
Q1,70,85,60
Q2,80,75,90
Q3,95,85,80
Q4,88,92,82
Q5,96,90,94
""",
    'reference_sales.csv': """region,2023,2024,2025
东部,82,91,105
西部,64,71,76
南部,51,59,68
""",
    'reference_slope.csv': """region,2024,2025
东部,78,84
西部,72,76
南部,69,79
北部,83,80
中部,74,71
""",
    'reference_terms.csv': """term,count
Cell,45
Gene,38
Protein,32
Pathway,28
Tissue,24
Expression,22
Genome,18
Signal,16
Model,14
Sample,12
Cluster,10
Network,8
""",
    'reference_venn_membership.csv': """item,A,B,C
1,1,0,0
2,1,0,1
3,1,0,1
4,1,0,1
5,1,1,1
6,1,1,0
7,1,1,0
8,1,1,0
9,0,1,0
10,0,1,1
11,0,1,1
12,0,1,1
13,0,0,1
14,0,0,1
""",
    'reference_voronoi_points.csv': """x,y
0.15,0.20
0.35,0.72
0.52,0.35
0.75,0.68
0.83,0.20
0.55,0.88
0.25,0.48
""",
    'reference_waterfall.csv': """label,change,measure
期初利润,1200,absolute
新客户收入,260,relative
渠道成本,-380,relative
运营成本,-140,relative
退款,-90,relative
期末利润,0,total
""",
    'sankey_flow.csv': """source,target,value
访问首页,查看产品,120
访问首页,直接离开,35
查看产品,加入购物车,70
查看产品,直接离开,50
加入购物车,完成购买,45
加入购物车,放弃购买,25
""",
    'sankey_paired_labels.csv': """sample,label_a,label_b
S01,Cluster 1,Type A
S02,Cluster 1,Type A
S03,Cluster 1,Type B
S04,Cluster 1,Type B
S05,Cluster 2,Type A
S06,Cluster 2,Type B
S07,Cluster 2,Type B
S08,Cluster 2,Type B
S09,Cluster 3,Type B
S10,Cluster 3,Type C
S11,Cluster 3,Type C
S12,Cluster 3,Type C
""",
    'task_metrics.csv': """model,Accuracy,Recall,F1,Calibration,Speed
Baseline,82,75,78,70,92
Model A,88,84,86,81,78
Model B,90,80,85,88,72
""",
}

def simulated():
    rng = np.random.default_rng(42)
    n = 180
    x = rng.normal(size=n)
    samples = pd.DataFrame(dict(x=x, y=.65*x+rng.normal(0,.6,n),
        z=rng.normal(size=n), value=rng.gamma(3,2,n),
        group=np.repeat(["A","B","C"],n//3)))
    return samples, rng

def generate(names=None, output_dir=None):
    out = Path(output_dir) if output_dir is not None else Path(__file__).resolve().parents[1] / "data"
    out.mkdir(parents=True, exist_ok=True)
    requested = set(ALL_FILES if names is None else names)
    unknown = requested - set(ALL_FILES)
    if unknown:
        raise ValueError(f"Unknown datasets: {sorted(unknown)}")
    for name in requested & TABLES.keys():
        (out/name).write_text(TABLES[name], encoding="utf-8")
    samples, rng = simulated()
    frames = {"reference_samples.csv": samples}
    frames["reference_categories.csv"] = pd.DataFrame(dict(category=list("ABCDE"),
        value=[12,25,18,30,15], other=[18,20,25,24,21], error=[2,3,2,4,2], width=[1,2,1.5,3,2.5]))
    t=np.arange(90)
    frames["reference_time.csv"]=pd.DataFrame(dict(date=pd.date_range("2025-01-01",periods=90),
        A=20+4*np.sin(t/8)+t/8,B=14+3*np.cos(t/11),C=8+2*np.sin(t/5),uncertainty=1+t/50))
    gx,gy=np.meshgrid(np.linspace(-3,3,45),np.linspace(-3,3,35))
    frames["reference_surface.csv"]=pd.DataFrame(dict(x=gx.ravel(),y=gy.ravel(),
        z=np.exp(-(gx**2+gy**2)/2).ravel()))
    rows=[]
    for branch in [-1,1]:
        for i in range(120):
            t=i/119
            rows.append([f"C{len(rows)+1:03}", "Early" if t<.22 else "Branch A" if branch>0 else "Branch B",
                4*t,branch*1.3*t*t+.09*np.sin(i*2.399+branch),.32,branch*.208*t])
    frames["cell_velocity.csv"]=pd.DataFrame(rows,columns=["cell_id","group","x","y","vx","vy"])
    values=[12,30,19,42,27,15,36,22,48]
    frames["fictional_regions.csv"]=pd.DataFrame(dict(region=range(9),x=np.tile([.5,1.5,2.5],3),
        y=np.repeat([.5,1.5,2.5],3),value=values,share=[.2,.5,.7,.4,.6,.3,.8,.5,.65]))
    if "fictional_spatial_points.csv" in requested:
        rows=[]
        for kind,seed in [("point",7),("density",11)]:
            spatial_rng=np.random.default_rng(seed)
            counter=0
            for i,value in enumerate(values):
                count=max(2,round(value/3)) if kind=="point" else value
                for x,y in spatial_rng.uniform([i%3,i//3],[i%3+1,i//3+1],(count,2)):
                    rows.append([kind,counter,f"R{i+1}",x,y]); counter+=1
        frames["fictional_spatial_points.csv"]=pd.DataFrame(rows,columns=["kind","point_id","region","x","y"])
    for name,frame in frames.items():
        if name in requested:
            frame.to_csv(out/name,index=False,float_format="%.5f" if name=="cell_velocity.csv" else None)
    if "fictional_regions.geojson" in requested:
        features=[]
        for i in range(9):
            x,y=i%3,i//3
            features.append(dict(type="Feature",id=str(i),properties={"name":f"R{i+1}"},
                geometry=dict(type="Polygon",coordinates=[[[x,y],[x+1,y],[x+1,y+1],[x,y+1],[x,y]]])))
        (out/"fictional_regions.geojson").write_text(json.dumps(dict(type="FeatureCollection",features=features)))
    if any(name.startswith("large_network_") for name in requested):
        # Retain the original RNG stream after the reference samples, for reproducibility.
        n=20000
        source=rng.integers(n,size=110000)
        target=(source//2500)*2500+rng.integers(2500,size=len(source))
        cross=rng.random(len(source))<.08
        target[cross]=rng.integers(n,size=cross.sum())
        edges=pd.DataFrame(dict(source=np.minimum(source,target),target=np.maximum(source,target)))
        edges=edges.query("source != target").drop_duplicates().reset_index(drop=True)
        nodes=pd.DataFrame(dict(node=np.arange(n),planted_group=np.arange(n)//2500))
        nodes.to_csv(out/"large_network_nodes.csv",index=False)
        edges.to_csv(out/"large_network_edges.csv.gz",index=False,compression={"method":"gzip","mtime":0})
        if requested & {"large_network_layout.csv","large_network_layout.json"}:
            generate_layout(nodes,edges,out)
    return out

def generate_layout(nodes,edges,out):
    import hashlib
    import random
    import igraph as ig
    ids=nodes.node.to_numpy(dtype=np.int64)
    endpoints=edges[["source","target"]].to_numpy(dtype=np.int64)
    params=dict(algorithm="fr_grid",iterations=400,seed=42,initial_scale="sqrt_n",igraph=ig.__version__)
    signature=hashlib.sha256(ids.tobytes()+endpoints.tobytes()+json.dumps(params,sort_keys=True).encode()).hexdigest()
    cache,meta=out/"large_network_layout.csv",out/"large_network_layout.json"
    if cache.exists() and meta.exists() and json.loads(meta.read_text()).get("signature")==signature:
        return
    graph=ig.Graph(n=len(nodes),edges=endpoints.tolist(),directed=False)
    ig.set_random_number_generator(random.Random(42))
    initial=np.random.default_rng(42).uniform(-.5,.5,(len(nodes),2))*np.sqrt(len(nodes))
    xy=np.asarray(graph.layout_fruchterman_reingold(niter=400,grid="grid",seed=initial.tolist()).coords)
    pd.DataFrame(dict(node=ids,x=xy[:,0],y=xy[:,1])).to_csv(cache,index=False)
    meta.write_text(json.dumps(dict(signature=signature,**params),indent=2))

ALL_FILES = ['brain_connectivity.csv', 'cell_cycle_angles.csv', 'cell_cycle_distribution.csv', 'cell_velocity.csv', 'fictional_flow_routes.csv', 'fictional_regions.csv', 'fictional_regions.geojson', 'fictional_spatial_points.csv', 'fictional_vector_field.csv', 'large_network_edges.csv.gz', 'large_network_layout.csv', 'large_network_layout.json', 'large_network_nodes.csv', 'reference_arc_edges.csv', 'reference_arc_nodes.csv', 'reference_categories.csv', 'reference_chernoff.csv', 'reference_circle_packing.csv', 'reference_delivery_span.csv', 'reference_hierarchy.csv', 'reference_hierarchy_values.csv', 'reference_hive_edges.csv', 'reference_hive_nodes.csv', 'reference_isotype.csv', 'reference_kpi.csv', 'reference_marimekko.csv', 'reference_network_edges.csv', 'reference_network_nodes.csv', 'reference_process_comparison.csv', 'reference_radial.csv', 'reference_rank_values.csv', 'reference_sales.csv', 'reference_samples.csv', 'reference_slope.csv', 'reference_surface.csv', 'reference_terms.csv', 'reference_time.csv', 'reference_venn_membership.csv', 'reference_voronoi_points.csv', 'reference_waterfall.csv', 'sankey_flow.csv', 'sankey_paired_labels.csv', 'task_metrics.csv']

def main(names=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir",type=Path,default=None)
    args=parser.parse_args()
    print(generate(names,args.output_dir))

if __name__ == "__main__":
    main()
