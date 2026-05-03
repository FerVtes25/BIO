import subprocess
from config import FASTTREE_EXE
from utils.timer import timer


@timer
def run_fasttree(alignment_file, output_tree):
    with open(output_tree, "w") as f:
        result = subprocess.run(
            [FASTTREE_EXE, "-nt", alignment_file],
            stdout=f,
            stderr=subprocess.PIPE,
            text=True,
        )
    if result.returncode != 0:
        raise RuntimeError(f"FastTree fallo:\n{result.stderr.strip()}")
    return output_tree