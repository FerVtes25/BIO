from Bio import Phylo
import matplotlib.pyplot as plt

def plot_tree(tree_file):
    tree = Phylo.read(tree_file, "newick")
    Phylo.draw(tree)