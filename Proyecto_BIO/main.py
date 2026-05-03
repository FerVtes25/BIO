from data.download import download_sequences
from alignment.muscle import run_muscle
from phylogeny.fasttree import run_fasttree
from visualization.plot_tree import plot_tree
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", required=True)
    parser.add_argument("--max_seqs", type=int, default=5)
    parser.add_argument("--min_len", type=int, default=100)
    parser.add_argument("--max_len", type=int, default=10000)

    args = parser.parse_args()

    fasta = download_sequences(
        args.query,
        "seqs.fasta",
        args.max_seqs,
        min_len=args.min_len,
        max_len=args.max_len,
    )
    aligned = run_muscle(fasta, "aligned.fasta")
    tree = run_fasttree(aligned, "tree.nwk")
    plot_tree(tree)

if __name__ == "__main__":
    main()