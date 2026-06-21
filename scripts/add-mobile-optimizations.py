from pathlib import Path
import runpy


# Kept for backwards compatibility with earlier workflow notes. The responsive
# implementation now lives in the rebalancing script so reruns don't reintroduce
# the old broad tablet/mobile breakpoint.
runpy.run_path(str(Path(__file__).with_name("rebalance-responsive-css.py")))
