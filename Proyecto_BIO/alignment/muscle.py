import subprocess
from config import MUSCLE_EXE
from utils.timer import timer

@timer
def run_muscle(input_fasta, output_fasta):
   cmd = [
      MUSCLE_EXE,
      "-align",
      input_fasta,
      "-output",
      output_fasta,
   ]
   try:
      subprocess.run(cmd, check=True, capture_output=True, text=True)
   except subprocess.CalledProcessError as exc:
      details = (exc.stderr or exc.stdout or "").strip()
      raise RuntimeError(
         "MUSCLE fallo.\n"
         f"Detalle: {details}"
      ) from exc
   return output_fasta