import argparse
import numpy as np
from .analysis import evaluate_feature

def main():
    p=argparse.ArgumentParser(prog="metafinder"); sub=p.add_subparsers(dest="cmd",required=True); sub.add_parser("demo")
    a=p.parse_args()
    if a.cmd=="demo":
        rng=np.random.default_rng(7); coords=np.c_[rng.uniform(-50,50,500),rng.uniform(-180,180,500)]; pos=np.abs(coords[:,1])<20
        print(evaluate_feature(coords,pos,min_positive=20,min_delta=100,min_mean_score=100,bootstrap_samples=250))
if __name__=="__main__": main()
