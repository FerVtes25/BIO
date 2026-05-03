from io import StringIO

from Bio import Entrez, SeqIO
from utils.timer import timer

Entrez.email = ""

@timer
def download_sequences(query, filename, max_results, min_len, max_len):
    handle = Entrez.esearch(db="nucleotide", term=query, retmax=max_results)
    record = Entrez.read(handle)
    ids = record["IdList"]
    if not ids:
        raise ValueError("No se encontraron secuencias para la consulta proporcionada.")

    handle = Entrez.efetch(db="nucleotide", id=ids, rettype="fasta", retmode="text")
    sequences = handle.read()

    records = list(SeqIO.parse(StringIO(sequences), "fasta"))
    filtered = [rec for rec in records if min_len <= len(rec.seq) <= max_len]

    if len(filtered) < 2:
        raise ValueError(
            f"Solo {len(filtered)} secuencias en rango {min_len}-{max_len} nt. "
        )

    with open(filename, "w") as f:
        SeqIO.write(filtered, f, "fasta")   

    return filename